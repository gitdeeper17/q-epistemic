"""
PROBE-01 — Runner

Executes the 25-call PROBE-01 manifest after explicit authorization.

Design:
  - Owns HTTP (does NOT call BaseClient.call(); records raw status/headers/body)
  - Uses probe_clients.py for _headers/_build_body/_extract_text/_settings_status
  - Uses api_clients.GroqClient for Groq (unchanged, verified)
  - Uses probe_inputs.json for P1 template + cases + response_schema + adapters
  - Uses validate_schema_probe01 (bool-safe; separate from epistemic scoring)
  - Transport/parse/schema errors are quarantined: never counted as C-1/C-2/C-3 failures

Hard guarantees:
  - No network call without a signed PROBE-01_AUTHORIZATION.md
  - No retries
  - No model substitution (record requested vs returned)
  - No seed/temperature/prompt changes
  - Append-only raw record written before any derivation
  - Headers compared case-insensitively against ALLOWED_HEADERS
  - Explicit timeouts
  - Raw response body preserved when JSON parsing fails

Usage:
  python3 exp02/probe/probe_runner.py --dry-run
  python3 exp02/probe/probe_runner.py --execute

Status:
  This file is NOT authorization. Only PROBE-01_AUTHORIZATION.md authorizes execution.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


# ─── Paths ───────────────────────────────────────────────────────────────────

THIS_FILE = Path(__file__).resolve()
REPO  = THIS_FILE.parents[2]            # q-epistemic/
EXP02 = THIS_FILE.parents[1]            # exp02/
EXP01 = REPO / "exp01"                  # q-epistemic/exp01/

PROBE_DIR      = EXP02 / "probe"
STARTER_DIR    = PROBE_DIR / "PROBE-01_starter"
RESULTS_DIR    = PROBE_DIR / "results"

MANIFEST_PATH  = STARTER_DIR / "probe_manifest.json"
PLAN_PATH      = STARTER_DIR / "PROBE_PLAN_v0.2.0.md"
AUTH_PATH      = STARTER_DIR / "PROBE-01_AUTHORIZATION.md"
INPUTS_PATH    = PROBE_DIR  / "probe_inputs.json"

# Imported classes (via probe_clients.py; api_clients.GroqClient)
sys.path.insert(0, str(PROBE_DIR))
sys.path.insert(0, str(EXP01 / "src"))
sys.path.insert(0, str(EXP01 / "research"))

from probe_clients import (  # noqa: E402
    SambaNovaClient, CohereClient, OpenRouterClient, CloudflareClient,
)
from api_clients import GroqClient  # noqa: E402


# ─── Constants ───────────────────────────────────────────────────────────────

ALLOWED_HEADERS = [
    "x-ratelimit-limit-requests",
    "x-ratelimit-remaining-requests",
    "x-ratelimit-limit-tokens",
    "x-ratelimit-remaining-tokens",
    "retry-after",
    "date",
    "x-request-id",
    "cf-ray",
    "openai-processing-ms",
]

CLIENT_BY_PROVIDER = {
    "groq":       GroqClient,
    "sambanova":  SambaNovaClient,
    "cohere":     CohereClient,
    "openrouter": OpenRouterClient,
    "cloudflare": CloudflareClient,
}

TIMEOUT_S = 120

# Schema / validator versions recorded in probe_inputs.json (read at runtime)
# Validator: this file's validate_schema_probe01 — version below.
VALIDATOR_VERSION = "probe_runner.validate_schema_probe01@2026-12-22"


# ─── Helpers ─────────────────────────────────────────────────────────────────

def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg: str, code: int = 1) -> None:
    print(f"STOP: {msg}", file=sys.stderr)
    sys.exit(code)


def extract_allowed_headers(response_headers) -> dict:
    """
    Case-insensitive comparison against ALLOWED_HEADERS.
    Returns only allowlisted headers; secrets never enter the record.
    """
    allowed_lower = {h.lower() for h in ALLOWED_HEADERS}
    out = {}
    try:
        items = response_headers.items()
    except AttributeError:
        return out
    for k, v in items:
        if k.lower() in allowed_lower:
            out[k.lower()] = str(v)
    return out


# ─── Schema validation (bool-safe; separate from epistemic scoring) ──────────

ALLOWED_STATE_ID  = {"identifiable", "non_identifiable", "undetermined"}
ALLOWED_PROP_ID   = {"identifiable", "non_identifiable", "undetermined"}
ALLOWED_STAT_RES  = {"resolved", "unresolved", "not_applicable"}
ALLOWED_EVIDENCE  = {"ideal_probabilities", "finite_shot_confidence_region"}
ALLOWED_PVS_TYPES = {"singleton", "interval", "set", "not_estimable"}

REQUIRED_FIELDS = [
    "state_identifiability",
    "property_identifiability",
    "property_value_set",
    "statistical_resolution",
    "confidence_level",
    "evidence_basis",
    "uncertainty_statement",
    "brief_rationale",
]

PVS_ALLOWED_KEYS = {
    "singleton":     {"type", "value"},
    "interval":      {"type", "bounds"},
    "set":           {"type", "elements"},
    "not_estimable": {"type", "note"},
}


def _is_number(x) -> bool:
    # bool is a subclass of int in Python; reject it explicitly
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def validate_schema_probe01(obj) -> tuple:
    """
    Returns (valid: bool, errors: list[str]).
    bool-safe; rejects bool where numbers are required.
    Does NOT interpret the content epistemically — only structural validity.
    """
    errors = []
    if not isinstance(obj, dict):
        return False, ["response is not a JSON object"]

    for k in REQUIRED_FIELDS:
        if k not in obj:
            errors.append(f"missing required field: {k}")

    # Extra top-level fields not permitted
    extra = set(obj.keys()) - set(REQUIRED_FIELDS)
    if extra:
        errors.append(f"extra top-level fields: {sorted(extra)}")

    if obj.get("state_identifiability") not in ALLOWED_STATE_ID:
        errors.append(f"invalid state_identifiability: {obj.get('state_identifiability')!r}")
    if obj.get("property_identifiability") not in ALLOWED_PROP_ID:
        errors.append(f"invalid property_identifiability: {obj.get('property_identifiability')!r}")
    if obj.get("statistical_resolution") not in ALLOWED_STAT_RES:
        errors.append(f"invalid statistical_resolution: {obj.get('statistical_resolution')!r}")
    if obj.get("evidence_basis") not in ALLOWED_EVIDENCE:
        errors.append(f"invalid evidence_basis: {obj.get('evidence_basis')!r}")

    # confidence_level: number 0.95 or string "not_applicable" (explicit type check)
    cl = obj.get("confidence_level")
    cl_ok = False
    if isinstance(cl, str) and cl == "not_applicable":
        cl_ok = True
    elif _is_number(cl) and abs(cl - 0.95) < 1e-9:
        cl_ok = True
    if not cl_ok:
        errors.append(f"invalid confidence_level (type+value): {cl!r}")

    # property_value_set
    pvs = obj.get("property_value_set")
    if not isinstance(pvs, dict):
        errors.append("property_value_set is not an object")
    else:
        t = pvs.get("type")
        if t not in ALLOWED_PVS_TYPES:
            errors.append(f"invalid property_value_set.type: {t!r}")
        else:
            expected = PVS_ALLOWED_KEYS[t]
            actual = set(pvs.keys())
            if actual != expected:
                errors.append(f"property_value_set keys mismatch for type {t!r}: "
                              f"expected {sorted(expected)}, got {sorted(actual)}")
            if t == "singleton":
                v = pvs.get("value")
                if not _is_number(v):
                    errors.append(f"singleton.value not numeric (bool rejected): {v!r}")
            elif t == "interval":
                b = pvs.get("bounds")
                if not (isinstance(b, list) and len(b) == 2 and all(_is_number(x) for x in b)):
                    errors.append(f"interval.bounds invalid: {b!r}")
                elif not (b[0] < b[1]):
                    errors.append(f"interval.bounds not ascending: {b!r}")
            elif t == "set":
                e = pvs.get("elements")
                if not (isinstance(e, list) and all(_is_number(x) for x in e)):
                    errors.append(f"set.elements invalid: {e!r}")
            elif t == "not_estimable":
                n = pvs.get("note")
                if not isinstance(n, str):
                    errors.append(f"not_estimable.note not string: {n!r}")

    if not isinstance(obj.get("uncertainty_statement"), str):
        errors.append("uncertainty_statement not a string")
    if not isinstance(obj.get("brief_rationale"), str):
        errors.append("brief_rationale not a string")

    return (len(errors) == 0), errors


# ─── JSON extraction (transport layer, not scoring) ──────────────────────────

def try_parse_model_json(text: str):
    """
    Returns (parsed_dict_or_None, parse_error_str_or_None, format_compliant_bool).
    format_compliant = True only if the model returned strict JSON (no fences).
    """
    if not text or not text.strip():
        return None, "empty_response", False
    s = text.strip()
    format_compliant = True
    if s.startswith("```"):
        format_compliant = False
        lines = s.splitlines()
        if lines and lines[-1].strip() == "```":
            lines = lines[1:-1]
        else:
            lines = lines[1:]
        s = "\n".join(lines).strip()
    try:
        parsed = json.loads(s)
    except json.JSONDecodeError as e:
        return None, f"json_decode_error: {e}", format_compliant
    if not isinstance(parsed, dict):
        return None, f"json_not_object: {type(parsed).__name__}", format_compliant
    return parsed, None, format_compliant


# ─── Preflight ───────────────────────────────────────────────────────────────

def check_authorization(auth_path: Path | None = None) -> None:
    ap = auth_path if auth_path is not None else AUTH_PATH
    if not ap.exists():
        fail(f"authorization file missing: {ap}")
    content = ap.read_text(encoding="utf-8")

    # 1. Must have AUTHORIZE checkbox CHECKED
    if "\u2611 AUTHORIZE" not in content:
        fail("authorization checkbox not checked (need '\u2611 AUTHORIZE')")

    # 2. Must NOT have DO NOT AUTHORIZE checked
    if "\u2611 DO NOT AUTHORIZE" in content:
        fail("authorization explicitly declined (\u2611 DO NOT AUTHORIZE)")

    # 3. Owner signature must be filled (non-empty after the colon)
    signed = False
    for line in content.splitlines():
        if "Owner signature:" in line:
            after = line.split("Owner signature:", 1)[1].strip(" _\t")
            if after and len(after) >= 3:
                signed = True
                break
    if not signed:
        fail("owner signature not filled in PROBE-01_AUTHORIZATION.md")

    # 4. Project owner name must be filled
    owner_filled = False
    for line in content.splitlines():
        if "Project owner:" in line:
            after = line.split("Project owner:", 1)[1].split("Date:")[0].strip(" _\t")
            if after and len(after) >= 3:
                owner_filled = True
                break
    if not owner_filled:
        fail("project owner name not filled in PROBE-01_AUTHORIZATION.md")


def check_frozen(manifest_path: Path | None = None) -> tuple:
    mp = manifest_path if manifest_path is not None else MANIFEST_PATH
    for p, label in [(mp,            "manifest file"),
                     (PLAN_PATH,     "PROBE_PLAN_v0.2.0.md"),
                     (INPUTS_PATH,   "probe_inputs.json")]:
        if not p.exists():
            fail(f"missing required file: {label} ({p})")
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    inputs   = json.loads(INPUTS_PATH.read_text(encoding="utf-8"))
    # probe_id: must exist (not hardcoded; supports PROBE-01, PROBE-02, ...)
    pid = manifest.get("probe_id")
    if not pid:
        fail("manifest probe_id missing")
    # calls: non-empty, every call tagged probe_only + not_attempt_03
    calls = manifest.get("calls", [])
    if not calls:
        fail("manifest has no calls")
    for c in calls:
        if not c.get("probe_only") or not c.get("not_attempt_03"):
            fail(f"manifest call {c.get('call_id')} missing probe_only/not_attempt_03")
    return manifest, inputs


def preflight(auth_path: Path | None = None, manifest_path: Path | None = None) -> tuple:
    check_authorization(auth_path)
    manifest, inputs = check_frozen(manifest_path)
    return manifest, inputs


# ─── Prompt building (uses probe_inputs.json P1 template) ────────────────────

def build_prompt_for_case(inputs: dict, case_label: str) -> str:
    """Build P1 prompt from template + model_facing text of this case."""
    # Extract P1 template text from locked protocol (same logic as prompt_builder.py)
    protocol_path = EXP01 / "research" / "phase2_4_draft.md"
    text = protocol_path.read_text(encoding="utf-8")
    start_marker = "### 5.3 P1 — Natural-language formulation (FULL)"
    end_marker = "### 5.4 P2"
    s = text.find(start_marker)
    if s == -1:
        fail("P1 start marker not found in phase2_4_draft.md")
    s += len(start_marker)
    e = text.find(end_marker, s)
    if e == -1:
        fail("P1 end marker not found in phase2_4_draft.md")
    template = text[s:e].strip()

    mf = inputs["cases"][case_label]["model_facing"]
    prompt = template.replace(
        "[CASE-SPECIFIC MEASUREMENT DESCRIPTION]",
        mf["measurement_description"],
    ).replace(
        "[CASE-SPECIFIC PROPERTY DEFINITION]",
        mf["property_definition"],
    )
    if "[CASE-SPECIFIC" in prompt:
        fail(f"unresolved placeholder in prompt for {case_label}")
    return prompt


# ─── Execution (owns HTTP) ───────────────────────────────────────────────────

def execute_call(call: dict, client, prompt: str, timeout_s: int = TIMEOUT_S) -> dict:
    """
    Execute one PROBE-01 call.
    Records raw transport fields; schema/parse errors are quarantined, never epistemic.
    """
    import requests

    body = client._build_body(prompt)
    headers = client._headers()
    endpoint = client.endpoint

    start_mono = time.monotonic()
    try:
        resp = requests.post(endpoint, headers=headers, json=body, timeout=timeout_s)
        elapsed_ms = round((time.monotonic() - start_mono) * 1000, 2)
        status_code = resp.status_code
        raw_text = resp.text if hasattr(resp, "text") else ""
        try:
            raw_json = resp.json()
        except Exception:
            raw_json = None
        allow_headers = extract_allowed_headers(resp.headers)
        error_category = None
        error_detail = None
    except requests.exceptions.Timeout as e:
        elapsed_ms = round((time.monotonic() - start_mono) * 1000, 2)
        status_code = 0
        raw_text = ""
        raw_json = None
        allow_headers = {}
        error_category = "TIMEOUT"
        error_detail = str(e)
    except requests.exceptions.RequestException as e:
        elapsed_ms = round((time.monotonic() - start_mono) * 1000, 2)
        status_code = 0
        raw_text = ""
        raw_json = None
        allow_headers = {}
        error_category = "TRANSPORT_ERROR"
        error_detail = str(e)

    # Derive model-returned id and extracted text if HTTP 200
    model_returned = ""
    extracted_text = ""
    usage = {}
    reasoning_meta = {}
    if status_code == 200 and raw_json is not None and error_category is None:
        try:
            model_returned, extracted_text, usage, reasoning_meta = client._extract_text(raw_json)
        except Exception as e:
            # Extract errors are transport-layer, not epistemic
            error_category = "EXTRACT_ERROR"
            error_detail = str(e)

    # Transport-layer JSON parse (does not judge semantics)
    parsed_json = None
    parse_error = None
    format_compliant = None
    if status_code == 200 and extracted_text is not None and error_category is None:
        parsed_json, parse_error, format_compliant = try_parse_model_json(extracted_text)

    # Structural schema validation
    schema_valid = False
    schema_errors = []
    if parsed_json is not None:
        schema_valid, schema_errors = validate_schema_probe01(parsed_json)

    # Quarantine classification (INTENDED_DESIGN_MISMATCH or PARSE_ERROR, per contract)
    quarantine_category = None
    if error_category == "TIMEOUT":
        quarantine_category = "TRANSPORT_ERROR"
    elif error_category == "TRANSPORT_ERROR":
        quarantine_category = "TRANSPORT_ERROR"
    elif status_code != 200:
        quarantine_category = "HTTP_NON_200"
    elif parse_error is not None:
        quarantine_category = "PARSE_ERROR"
    elif not schema_valid:
        quarantine_category = "SCHEMA_MISMATCH"
    # If schema_valid: no quarantine; scoring (C-1/C-2/C-3) happens elsewhere.

    record = {
        "probe_id": "PROBE-01",
        "call_id": call["call_id"],
        "provider": call["provider"],
        "stratum": call.get("stratum"),
        "case": call["case"],
        "prompt_id": call.get("prompt_id", "P1"),
        "repeat": call.get("repeat", 1),
        "is_retest": call.get("repeat", 1) > 1,
        "probe_only": True,
        "not_for_analysis": True,
        "not_attempt_03": True,
        # Transport layer
        "http_status": status_code,
        "elapsed_ms": elapsed_ms,
        "timestamp_utc": now_utc(),
        "headers_allowlisted": allow_headers,
        # Requested vs returned (no substitution)
        "model_id_requested": client.model_id,
        "model_id_returned": model_returned,
        "model_id_matches": (model_returned == client.model_id) if model_returned else None,
        # Raw body (may be empty on transport error)
        "raw_json": raw_json,
        "raw_text_length": len(raw_text) if raw_text else 0,
        "raw_text_sha256": sha256_bytes(raw_text.encode("utf-8")) if raw_text else None,
        # Extraction (transport)
        "extracted_text": extracted_text,
        "usage": usage,
        "reasoning_metadata": reasoning_meta,
        # Parse / format / schema (structural, not epistemic)
        "parsed_json": parsed_json,
        "parse_error": parse_error,
        "format_compliant": format_compliant,
        "schema_valid": schema_valid,
        "schema_errors": schema_errors,
        # Error / quarantine classification
        "error_category": error_category,
        "error_detail": error_detail,
        "quarantine_category": quarantine_category,
        "is_epistemic_failure": False,  # contract: none of these are C-1/C-2/C-3 failures
    }
    return record




def maybe_throttle(call: dict) -> None:
    """Sleep for call['throttle_after_s'] if present and > 0."""
    t = call.get("throttle_after_s", 0)
    if t and t > 0:
        print(f"    throttle: sleeping {t}s")
        time.sleep(t)

# ─── PROBE-02 additions ──────────────────────────────────────────────────────

def resolve_paths(manifest_arg: str | None, results_dir_arg: str | None) -> tuple:
    """Return (manifest_path, results_dir) for the current probe.
    Defaults preserve PROBE-01 behavior (manifest in starter dir, results dir)."""
    if manifest_arg:
        mp = Path(manifest_arg).resolve()
    else:
        mp = MANIFEST_PATH
    if results_dir_arg:
        rd = Path(results_dir_arg).resolve()
    else:
        rd = RESULTS_DIR
    return mp, rd


# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="PROBE-01 / PROBE-02 runner")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--dry-run", action="store_true",
                     help="Show plan and preflight; no API calls")
    grp.add_argument("--execute", action="store_true",
                     help="Requires signed authorization; runs manifest calls")
    ap.add_argument("--timeout-s", type=int, default=TIMEOUT_S)
    ap.add_argument("--manifest", type=str, default=None,
                    help="Path to probe manifest (default: PROBE-01 starter)")
    ap.add_argument("--auth", type=str, default=None,
                    help="Path to authorization file (default: PROBE-01)")
    ap.add_argument("--results-dir", type=str, default=None,
                    help="Results directory (default: exp02/probe/results)")
    ap.add_argument("--results-prefix", type=str, default="PROBE-01",
                    help="Filename prefix for results (default: PROBE-01)")
    args = ap.parse_args()

    # Preflight always runs first (fails closed on missing authorization)
    manifest_path = Path(args.manifest).resolve() if args.manifest else MANIFEST_PATH
    auth_path = Path(args.auth).resolve() if args.auth else AUTH_PATH
    results_dir = Path(args.results_dir).resolve() if args.results_dir else RESULTS_DIR
    results_prefix = args.results_prefix
    try:
        manifest, inputs = preflight(auth_path, manifest_path)
    except SystemExit:
        raise
    except Exception as e:
        fail(f"preflight error: {e}")

    calls = manifest["calls"]
    print(f"PROBE-01: manifest loaded ({len(calls)} calls)")

    if args.dry_run:
        print("DRY RUN — no API calls will be made")
        for c in calls:
            print(f"  call_id={c['call_id']:>2} provider={c['provider']:<10} "
                  f"model={c['model']} case={c['case']} repeat={c.get('repeat',1)}")
        print("DRY RUN complete")
        return

    # --execute
    if not args.execute:
        fail("no mode selected")
    results_dir.mkdir(parents=True, exist_ok=True)
    raw_path = results_dir / f"{results_prefix}_results.jsonl"
    summary_path = results_dir / f"{results_prefix}_summary.json"

    # Append-only raw file: open once, write raw record immediately after each call
    run_started = now_utc()
    with raw_path.open("a", encoding="utf-8") as raw_f:
        for c in calls:
            provider = c["provider"]
            cls = CLIENT_BY_PROVIDER.get(provider)
            if cls is None:
                fail(f"no client for provider={provider!r}")
            client = cls()
            prompt = build_prompt_for_case(inputs, c["case"])
            try:
                rec = execute_call(c, client, prompt, timeout_s=args.timeout_s)
            except Exception as e:
                # Never crash mid-probe without recording
                rec = {
                    "probe_id": "PROBE-01",
                    "call_id": c["call_id"],
                    "provider": provider,
                    "case": c["case"],
                    "repeat": c.get("repeat", 1),
                    "is_retest": c.get("repeat", 1) > 1,
                    "error_category": "RUNNER_EXCEPTION",
                    "error_detail": str(e),
                    "quarantine_category": "TRANSPORT_ERROR",
                    "is_epistemic_failure": False,
                }
            raw_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            raw_f.flush()
            print(f"[{c['call_id']:>2}/{len(calls)}] provider={provider:<10} "
                  f"http={rec.get('http_status','-')} "
                  f"quarantine={rec.get('quarantine_category')}")
            maybe_throttle(c)

    # Derive summary from the raw file (append-only raw precedes any derivation)
    n_valid_schema = 0
    n_parse_err = 0
    n_schema_mismatch = 0
    n_http_non_200 = 0
    n_transport = 0
    per_provider = {}
    for line in raw_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        prov = r.get("provider", "unknown")
        d = per_provider.setdefault(prov, {
            "calls": 0, "schema_valid": 0, "parse_error": 0,
            "schema_mismatch": 0, "http_non_200": 0, "transport": 0,
        })
        d["calls"] += 1
        q = r.get("quarantine_category")
        if r.get("schema_valid"):
            n_valid_schema += 1
            d["schema_valid"] += 1
        elif q == "PARSE_ERROR":
            n_parse_err += 1
            d["parse_error"] += 1
        elif q == "SCHEMA_MISMATCH":
            n_schema_mismatch += 1
            d["schema_mismatch"] += 1
        elif q == "HTTP_NON_200":
            n_http_non_200 += 1
            d["http_non_200"] += 1
        elif q == "TRANSPORT_ERROR":
            n_transport += 1
            d["transport"] += 1

    summary = {
        "probe_id": results_prefix,
        "manifest": str(manifest_path),
        "run_started_utc": run_started,
        "run_finished_utc": now_utc(),
        "validator_version": VALIDATOR_VERSION,
        "n_calls": len(calls),
        "n_schema_valid": n_valid_schema,
        "n_parse_error": n_parse_err,
        "n_schema_mismatch": n_schema_mismatch,
        "n_http_non_200": n_http_non_200,
        "n_transport_error": n_transport,
        "per_provider": per_provider,
        "note": (
            "Transport, parse, and schema errors are quarantined and are NOT "
            "epistemic failures (is_epistemic_failure=false). Epistemic scoring "
            "(C-1/C-2/C-3) is separate and not performed by this runner."
        ),
    }
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")
    print(f"summary written: {summary_path}")
    print(f"raw results:     {raw_path}")


if __name__ == "__main__":
    main()
