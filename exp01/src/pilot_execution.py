"""
Q-EPISTEMIC — Pilot Execution Script

Executes the 120 active calls per the frozen permutation (Section 16).
No retries. One attempt per active slot.

Per Section 6.5 and pilot authorization (2026-12-21):
- No silent retries, no seed replacement, no resampling.
- No protocol/data/prompt modification.
- Transport/schema validation separated from scientific scoring.

Usage:
    cd exp01/src
    python3 pilot_execution.py

Outputs:
    exp01/artifacts/responses/slot-{position:03d}.json   (per call)
    exp01/artifacts/logs/execution_log.jsonl             (one line per call)
    exp01/artifacts/pilot_summary.json
    exp01/artifacts/manifest.json
"""

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# Add parent dir for imports
SRC_DIR = Path(__file__).resolve().parent
EXP01_DIR = SRC_DIR.parent
sys.path.insert(0, str(SRC_DIR))

from api_clients import CLIENTS_BY_SLOT, get_client
from case_texts import CASE_ID_TO_LABEL
from prompt_builder import build_all_prompts


# === Paths ===

EXECUTION_ORDER_PATH = EXP01_DIR / "config" / "execution_order.json"
ARTIFACTS_DIR = EXP01_DIR / "artifacts"
RESPONSES_DIR = ARTIFACTS_DIR / "responses"
LOGS_DIR = ARTIFACTS_DIR / "logs"
SUMMARY_PATH = ARTIFACTS_DIR / "pilot_summary.json"
MANIFEST_PATH = ARTIFACTS_DIR / "manifest.json"
LOG_FILE = LOGS_DIR / "execution_log.jsonl"


# === Schema validation (Section 6, per-exact-shape) ===

ALLOWED_STATE_ID = {"identifiable", "non_identifiable", "undetermined"}
ALLOWED_PROP_ID = {"identifiable", "non_identifiable", "undetermined"}
ALLOWED_STAT_RES = {"resolved", "unresolved", "not_applicable"}
ALLOWED_EVIDENCE = {"ideal_probabilities", "finite_shot_confidence_region"}
ALLOWED_VALUE_SET_TYPES = {"singleton", "interval", "set", "not_estimable"}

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


def validate_schema(obj) -> tuple:
    """
    Returns (valid: bool, errors: list[str]).
    Enforces exact per-type property_value_set shapes from Section 6.
    """
    errors = []

    if not isinstance(obj, dict):
        return False, ["response is not a JSON object"]

    # Required fields
    for k in REQUIRED_FIELDS:
        if k not in obj:
            errors.append(f"missing required field: {k}")

    # Enum validations
    if obj.get("state_identifiability") not in ALLOWED_STATE_ID:
        errors.append(f"invalid state_identifiability: {obj.get('state_identifiability')!r}")

    if obj.get("property_identifiability") not in ALLOWED_PROP_ID:
        errors.append(f"invalid property_identifiability: {obj.get('property_identifiability')!r}")

    if obj.get("statistical_resolution") not in ALLOWED_STAT_RES:
        errors.append(f"invalid statistical_resolution: {obj.get('statistical_resolution')!r}")

    if obj.get("evidence_basis") not in ALLOWED_EVIDENCE:
        errors.append(f"invalid evidence_basis: {obj.get('evidence_basis')!r}")

    # confidence_level: 0.95 or "not_applicable"
    cl = obj.get("confidence_level")
    if cl not in (0.95, "not_applicable"):
        errors.append(f"invalid confidence_level: {cl!r}")

    # property_value_set — exact shape per type
    pvs = obj.get("property_value_set")
    if not isinstance(pvs, dict):
        errors.append("property_value_set is not an object")
    else:
        t = pvs.get("type")
        if t not in ALLOWED_VALUE_SET_TYPES:
            errors.append(f"invalid property_value_set.type: {t!r}")
        else:
            allowed_keys_by_type = {
                "singleton": {"type", "value"},
                "interval": {"type", "bounds"},
                "set": {"type", "elements"},
                "not_estimable": {"type", "note"},
            }
            expected_keys = allowed_keys_by_type[t]
            actual_keys = set(pvs.keys())
            if actual_keys != expected_keys:
                errors.append(
                    f"property_value_set keys mismatch for type {t!r}: "
                    f"expected {sorted(expected_keys)}, got {sorted(actual_keys)}"
                )
            # Type-specific value validation
            if t == "singleton":
                v = pvs.get("value")
                if not isinstance(v, (int, float)):
                    errors.append(f"singleton.value not numeric: {v!r}")
            elif t == "interval":
                b = pvs.get("bounds")
                if not (isinstance(b, list) and len(b) == 2 and all(isinstance(x, (int, float)) for x in b)):
                    errors.append(f"interval.bounds invalid: {b!r}")
                elif not (b[0] < b[1]):
                    errors.append(f"interval.bounds not ascending: {b!r}")
            elif t == "set":
                e = pvs.get("elements")
                if not (isinstance(e, list) and all(isinstance(x, (int, float)) for x in e)):
                    errors.append(f"set.elements invalid: {e!r}")
            elif t == "not_estimable":
                n = pvs.get("note")
                if not isinstance(n, str):
                    errors.append(f"not_estimable.note not string: {n!r}")

    # uncertainty_statement, brief_rationale: strings
    if not isinstance(obj.get("uncertainty_statement"), str):
        errors.append("uncertainty_statement not a string")
    if not isinstance(obj.get("brief_rationale"), str):
        errors.append("brief_rationale not a string")

    return (len(errors) == 0), errors


# === SHA-256 helpers ===

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def now_utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# === Response parsing ===

def try_parse_model_json(text: str):
    """
    Try to parse the model's extracted text as a JSON object.
    Returns (parsed: dict | None, parse_error: str | None).
    """
    if not text or not text.strip():
        return None, "empty_response"

    s = text.strip()
    # Strip markdown fences if present (defensive; protocol says no fences, but be tolerant)
    if s.startswith("```"):
        # Remove first line (``` or ```json) and last ```
        lines = s.splitlines()
        if lines and lines[-1].strip() == "```":
            lines = lines[1:-1]
        else:
            lines = lines[1:]
        s = "\n".join(lines).strip()

    try:
        parsed = json.loads(s)
        if not isinstance(parsed, dict):
            return None, f"json_not_object: {type(parsed).__name__}"
        return parsed, None
    except json.JSONDecodeError as e:
        return None, f"json_decode_error: {e}"
    except Exception as e:
        return None, f"parse_error: {e}"


# === Main ===

def load_execution_order():
    return json.loads(EXECUTION_ORDER_PATH.read_text(encoding="utf-8"))


def main():
    start_time = time.time()
    started_at = now_utc_iso()

    print("════════════════════════════════════════════════════════════")
    print("Q-EPISTEMIC — Pilot Execution")
    print("════════════════════════════════════════════════════════════")
    print(f"Started at: {started_at}")
    print()

    # Ensure output dirs
    RESPONSES_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    # Load execution order
    order_data = load_execution_order()
    slots = order_data["execution_order"]
    print(f"Loaded execution order: {len(slots)} total slots")

    # Build all prompts
    prompts = build_all_prompts()
    print(f"Loaded {len(prompts)} prompts")

    # Active slots in permutation order
    active_slots = [s for s in slots if s["status"] == "active"]
    excluded_slots = [s for s in slots if s["status"] == "excluded"]
    print(f"Active slots: {len(active_slots)} (expected 120)")
    print(f"Excluded slots: {len(excluded_slots)} (expected 24)")
    print()

    if len(active_slots) != 120:
        raise RuntimeError(f"Expected 120 active slots, got {len(active_slots)}")

    # Log file (truncate)
    LOG_FILE.write_text("", encoding="utf-8")

    # Track counts
    counts = {
        "active_total": len(active_slots),
        "executed": 0,
        "success_http_200": 0,
        "success_http_200_schema_valid": 0,
        "success_http_200_schema_invalid": 0,
        "http_error_non_200": 0,
        "transport_error": 0,
    }

    # Iterate active slots (in permutation order by execution_position)
    for slot in active_slots:
        pos = slot["execution_position"]
        model_slot = slot["model_slot"]
        case_id = slot["case"]
        prompt_variant = slot["prompt"]
        repeat = slot["repeat"]
        internal_label = CASE_ID_TO_LABEL.get(case_id, "unknown")

        prompt_key = (case_id, prompt_variant)
        prompt_text = prompts[prompt_key]

        print(f"[{pos:03d}/144] model_slot={model_slot} case={case_id} ({internal_label}) prompt={prompt_variant} repeat={repeat}")

        # Call
        t0 = time.time()
        try:
            client = get_client(model_slot)
            result = client.call(prompt_text)
            call_error = result.error
            http_status = result.http_status
        except Exception as e:
            # Fatal error in client — record as transport error
            call_error = f"client_exception: {e}"
            http_status = 0
            result = None
        elapsed_ms = int((time.time() - t0) * 1000)

        # Build response record
        if result is not None and http_status == 200 and call_error is None:
            counts["success_http_200"] += 1

            # Parse model output
            parsed_json, parse_error = try_parse_model_json(result.extracted_text)

            # Schema validation
            if parsed_json is not None:
                schema_valid, schema_errors = validate_schema(parsed_json)
            else:
                schema_valid, schema_errors = False, [parse_error or "no_parsed_json"]

            if schema_valid:
                counts["success_http_200_schema_valid"] += 1
            else:
                counts["success_http_200_schema_invalid"] += 1

            response_record = {
                "execution_position": pos,
                "model_slot": model_slot,
                "case_id": case_id,
                "internal_label": internal_label,
                "prompt_variant": prompt_variant,
                "repeat_index": repeat,
                "provider": result.provider,
                "model_id_requested": result.model_id_requested,
                "model_id_returned": result.model_id_returned,
                "http_status": http_status,
                "timestamp_utc": result.timestamp_utc,
                "request_id": result.request_id,
                "elapsed_ms": elapsed_ms,
                "attempt_count": 1,
                "raw_response": result.raw_response,
                "extracted_text": result.extracted_text,
                "parsed_json": parsed_json,
                "parse_error": parse_error,
                "schema_valid": schema_valid,
                "schema_errors": schema_errors,
                "usage": result.usage,
                "reasoning_metadata": result.reasoning_metadata,
                "settings_applied": result.settings_applied,
                "settings_status": result.settings_status,
                "error": None,
            }
        else:
            if http_status == 0:
                counts["transport_error"] += 1
            elif http_status != 200:
                counts["http_error_non_200"] += 1

            response_record = {
                "execution_position": pos,
                "model_slot": model_slot,
                "case_id": case_id,
                "internal_label": internal_label,
                "prompt_variant": prompt_variant,
                "repeat_index": repeat,
                "provider": result.provider if result else "unknown",
                "model_id_requested": result.model_id_requested if result else "unknown",
                "model_id_returned": result.model_id_returned if result else "",
                "http_status": http_status,
                "timestamp_utc": result.timestamp_utc if result else now_utc_iso(),
                "request_id": result.request_id if result else f"failed-{pos}",
                "elapsed_ms": elapsed_ms,
                "attempt_count": 1,
                "raw_response": result.raw_response if result else {},
                "extracted_text": result.extracted_text if result else "",
                "parsed_json": None,
                "parse_error": call_error or "http_error",
                "schema_valid": False,
                "schema_errors": [call_error or f"http_status={http_status}"],
                "usage": result.usage if result else {},
                "reasoning_metadata": result.reasoning_metadata if result else {},
                "settings_applied": result.settings_applied if result else {},
                "settings_status": result.settings_status if result else {},
                "error": call_error or f"http_status={http_status}",
            }

        # SHA-256 of raw response and extracted text
        raw_bytes = json.dumps(response_record["raw_response"], sort_keys=True, ensure_ascii=False).encode("utf-8")
        response_record["sha256_raw_response"] = sha256_bytes(raw_bytes)

        text_bytes = (response_record["extracted_text"] or "").encode("utf-8")
        response_record["sha256_extracted_text"] = sha256_bytes(text_bytes)

        # Save response file
        resp_file = RESPONSES_DIR / f"slot-{pos:03d}.json"
        resp_file.write_text(json.dumps(response_record, indent=2, ensure_ascii=False), encoding="utf-8")

        # Log line
        log_line = {
            "execution_position": pos,
            "model_slot": model_slot,
            "case_id": case_id,
            "prompt_variant": prompt_variant,
            "repeat_index": repeat,
            "provider": response_record["provider"],
            "http_status": response_record["http_status"],
            "schema_valid": response_record["schema_valid"],
            "attempt_count": 1,
            "timestamp_utc": response_record["timestamp_utc"],
            "request_id": response_record["request_id"],
            "elapsed_ms": elapsed_ms,
            "error": response_record["error"],
        }
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(log_line, ensure_ascii=False) + "\n")

        counts["executed"] += 1

        print(f"    http={response_record['http_status']} schema_valid={response_record['schema_valid']} elapsed={elapsed_ms}ms")

    # Summary
    total_elapsed = time.time() - start_time
    summary = {
        "started_at": started_at,
        "finished_at": now_utc_iso(),
        "total_elapsed_s": round(total_elapsed, 2),
        "counts": counts,
        "responses_dir": str(RESPONSES_DIR),
        "log_file": str(LOG_FILE),
        "n_active_slots": len(active_slots),
        "n_excluded_slots": len(excluded_slots),
    }
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    # Manifest with SHA-256 of all outputs
    manifest = {
        "generated_at": now_utc_iso(),
        "response_files": {},
        "log_file": {},
        "summary_file": {},
    }
    for resp_file in sorted(RESPONSES_DIR.glob("slot-*.json")):
        manifest["response_files"][resp_file.name] = sha256_file(resp_file)
    manifest["log_file"][LOG_FILE.name] = sha256_file(LOG_FILE)
    manifest["summary_file"][SUMMARY_PATH.name] = sha256_file(SUMMARY_PATH)

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    print()
    print("════════════════════════════════════════════════════════════")
    print("SUMMARY")
    print("════════════════════════════════════════════════════════════")
    print(f"Total elapsed: {round(total_elapsed, 2)}s")
    print(f"Active slots executed: {counts['executed']} / {counts['active_total']}")
    print(f"HTTP 200: {counts['success_http_200']}")
    print(f"  schema_valid: {counts['success_http_200_schema_valid']}")
    print(f"  schema_invalid: {counts['success_http_200_schema_invalid']}")
    print(f"HTTP non-200: {counts['http_error_non_200']}")
    print(f"Transport errors: {counts['transport_error']}")
    print()
    print(f"Summary: {SUMMARY_PATH}")
    print(f"Manifest: {MANIFEST_PATH}")
    print(f"Log: {LOG_FILE}")
    print(f"Responses: {RESPONSES_DIR}")
    print()
    print("════════════════════════════════════════════════════════════")


if __name__ == "__main__":
    main()
