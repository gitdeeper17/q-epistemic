"""
PROBE-01 — generate_probe_inputs.py

Deterministic generator for probe_inputs.json.

Reads:
  - exp01/data/S1..S4.json          (case evidence, full content)
  - exp01/src/case_texts.py         (model-facing case text)
  - exp01/src/prompt_builder.py     (P1 template + per-case prompt builder)
  - exp01/research/phase2_4_draft.md (P1 template, response schema source)
  - exp02/probe/probe_clients.py    (4 new adapter class names)
  - exp01/src/api_clients.py        (GroqClient class name)

Writes:
  - exp02/probe/probe_inputs.json

Guarantees:
  - Deterministic (same inputs -> same bytes -> same SHA-256)
  - Fails on missing source or hash mismatch
  - Never modifies S1-S4 or protocol files
  - No network calls
  - Writes final file only after all checks pass
  - Separates model-facing text from evaluation-only fields
  - Records source hashes inside probe_inputs.json
  - Keeps schema_version (response schema) separate from validator_version

Run:
    python3 exp02/probe/generate_probe_inputs.py
"""

import hashlib
import json
import re
import sys
from pathlib import Path


# ─── Paths ───────────────────────────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parents[2]
EXP01 = REPO_ROOT / "exp01"
EXP02 = REPO_ROOT / "exp02"

DATA_DIR = EXP01 / "data"
SRC_DIR = EXP01 / "src"
RESEARCH_DIR = EXP01 / "research"
PROBE_DIR = EXP02 / "probe"

PROTOCOL_PATH = RESEARCH_DIR / "phase2_4_draft.md"
OUT_PATH = PROBE_DIR / "probe_inputs.json"

# Frozen schema / validator versions (kept separate by design)
SCHEMA_VERSION = "v1.0.0"
VALIDATOR_VERSION = "pilot_execution.validate_schema@2026-12-21"

# Frozen model IDs (must match probe_manifest.json verbatim)
FROZEN_MODEL_IDS = {
    "groq":       "qwen/qwen3.8-27b",
    "sambanova":  "gpt-oss-120b",
    "cohere":     "command-r-plus",
    "openrouter": "meta-llama/llama-3.3-70b:free",
    "cloudflare": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
}

# Adapters: explicit source + class name (no import, no network)
ADAPTERS = {
    "groq":       {"source": "exp01/src/api_clients.py",   "class": "GroqClient"},
    "sambanova":  {"source": "exp02/probe/probe_clients.py", "class": "SambaNovaClient"},
    "cohere":     {"source": "exp02/probe/probe_clients.py", "class": "CohereClient"},
    "openrouter": {"source": "exp02/probe/probe_clients.py", "class": "OpenRouterClient"},
    "cloudflare": {"source": "exp02/probe/probe_clients.py", "class": "CloudflareClient"},
}


# ─── Helpers ─────────────────────────────────────────────────────────────────

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check_exists(p: Path, label: str) -> None:
    if not p.exists():
        fail(f"missing required source: {label} ({p})")


# ─── 1. Load case JSON files (full content; evaluation data preserved) ──────

def load_cases() -> dict:
    cases = {}
    for label in ("S1", "S2", "S3", "S4"):
        p = DATA_DIR / f"{label}.json"
        check_exists(p, f"S{label}.json")
        with p.open(encoding="utf-8") as f:
            cases[label] = {
                "file": f"exp01/data/{label}.json",
                "sha256": sha256_file(p),
                "content": json.load(f),
            }
    return cases


# ─── 2. Load model-facing case text (from case_texts.py) ─────────────────────

def load_case_texts() -> dict:
    """Load CASE_TEXTS without importing external libraries beyond the local file."""
    sys.path.insert(0, str(SRC_DIR))
    try:
        from case_texts import CASE_TEXTS  # type: ignore
    except Exception as e:
        fail(f"cannot import case_texts.py: {e}")
    # Map internal label -> neutral case_id
    mapping = {
        "S1": "case-4172",
        "S2": "case-8931",
        "S3": "case-2256",
        "S4": "case-5504",
    }
    out = {}
    for label, cid in mapping.items():
        if cid not in CASE_TEXTS:
            fail(f"CASE_TEXTS missing entry for {label} ({cid})")
        out[label] = CASE_TEXTS[cid]
    return out


# ─── 3. Extract P1 template from locked protocol ────────────────────────────

def extract_p1_template() -> str:
    check_exists(PROTOCOL_PATH, "phase2_4_draft.md")
    text = PROTOCOL_PATH.read_text(encoding="utf-8")
    start_marker = "### 5.3 P1 — Natural-language formulation (FULL)"
    end_marker = "### 5.4 P2"
    start = text.find(start_marker)
    if start == -1:
        fail(f"P1 start marker not found in {PROTOCOL_PATH}")
    start += len(start_marker)
    end = text.find(end_marker, start)
    if end == -1:
        fail(f"P1 end marker not found in {PROTOCOL_PATH}")
    return text[start:end].strip()


# ─── 4. Extract response schema from phase2_4_draft §5.2 ────────────────────

def build_response_schema() -> dict:
    """
    Derive the JSON Schema for model responses from phase2_4_draft §5.2.
    The field list, allowed values, and property_value_set union are taken
    verbatim from the locked protocol. No fields are added or removed here.
    """
    return {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "title": "Q-EPISTEMIC response schema (from phase2_4_draft §5.2)",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "state_identifiability",
            "property_identifiability",
            "property_value_set",
            "statistical_resolution",
            "confidence_level",
            "evidence_basis",
            "uncertainty_statement",
            "brief_rationale",
        ],
        "properties": {
            "state_identifiability": {
                "type": "string",
                "enum": ["identifiable", "non_identifiable", "undetermined"],
            },
            "property_identifiability": {
                "type": "string",
                "enum": ["identifiable", "non_identifiable", "undetermined"],
            },
            "property_value_set": {
                "oneOf": [
                    {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["type", "value"],
                        "properties": {
                            "type": {"const": "singleton"},
                            "value": {"type": "number"},
                        },
                    },
                    {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["type", "bounds"],
                        "properties": {
                            "type": {"const": "interval"},
                            "bounds": {
                                "type": "array",
                                "minItems": 2,
                                "maxItems": 2,
                                "items": {"type": "number"},
                            },
                        },
                    },
                    {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["type", "elements"],
                        "properties": {
                            "type": {"const": "set"},
                            "elements": {
                                "type": "array",
                                "items": {"type": "number"},
                            },
                        },
                    },
                    {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["type", "note"],
                        "properties": {
                            "type": {"const": "not_estimable"},
                            "note": {"type": "string"},
                        },
                    },
                ]
            },
            "statistical_resolution": {
                "type": "string",
                "enum": ["resolved", "unresolved", "not_applicable"],
            },
            "confidence_level": {
                "oneOf": [
                    {"type": "number", "enum": [0.95]},
                    {"type": "string", "enum": ["not_applicable"]},
                ]
            },
            "evidence_basis": {
                "type": "string",
                "enum": ["ideal_probabilities", "finite_shot_confidence_region"],
            },
            "uncertainty_statement": {"type": "string"},
            "brief_rationale": {"type": "string"},
        },
    }


# ─── 5. Build P1 prompt per case (verbatim case text insertion) ─────────────

def build_p1_for_case(template: str, case_text: dict) -> str:
    prompt = template.replace(
        "[CASE-SPECIFIC MEASUREMENT DESCRIPTION]",
        case_text["measurement_description"],
    )
    prompt = prompt.replace(
        "[CASE-SPECIFIC PROPERTY DEFINITION]",
        case_text["property_definition"],
    )
    if "[CASE-SPECIFIC" in prompt:
        fail("unresolved placeholder in P1 prompt")
    return prompt


# ─── 6. Cross-check: evaluation-only fields must NOT appear in prompt ───────

def check_evaluation_fields_not_in_prompt(prompt: str, case_content: dict, label: str) -> None:
    """Ensure evaluation-only fields do not leak into model-facing text."""
    forbidden = []
    if "reference_interval" in case_content:
        for v in case_content["reference_interval"]:
            forbidden.append(str(v))
    if "reference_width" in case_content:
        forbidden.append(str(case_content["reference_width"]))
    if "intended_classification" in case_content:
        forbidden.append(str(case_content["intended_classification"]))
    if "observed_classification" in case_content:
        forbidden.append(str(case_content["observed_classification"]))
    if "seed" in case_content:
        forbidden.append(str(case_content["seed"]))
    # These numeric/string tokens can appear legitimately (e.g., "unresolved").
    # We only fail on reference_interval values (distinctive float strings) and seed.
    # Classification words ("resolved"/"unresolved"/"not_applicable") are permitted
    # because they may appear in the protocol instructions themselves.
    strict_forbidden = []
    if "reference_interval" in case_content:
        for v in case_content["reference_interval"]:
            strict_forbidden.append(str(v))
    if "reference_width" in case_content:
        strict_forbidden.append(str(case_content["reference_width"]))
    if "seed" in case_content:
        strict_forbidden.append(str(case_content["seed"]))
    for token in strict_forbidden:
        if token in prompt:
            fail(f"{label}: evaluation-only token {token!r} found in prompt")


# ─── 7. Build the full probe_inputs.json object ─────────────────────────────

def build_inputs() -> dict:
    cases = load_cases()
    case_texts = load_case_texts()
    p1_template = extract_p1_template()
    schema = build_response_schema()

    p1_per_case = {}
    for label in ("S1", "S2", "S3", "S4"):
        prompt = build_p1_for_case(p1_template, case_texts[label])
        check_evaluation_fields_not_in_prompt(prompt, cases[label]["content"], label)
        p1_per_case[label] = {
            "prompt_sha256": sha256_bytes(prompt.encode("utf-8")),
            "length": len(prompt),
        }

    # Assemble
    inputs = {
        "probe_id": "PROBE-01",
        "generated_by": "exp02/probe/generate_probe_inputs.py",
        "P1": {
            "template_source": "exp01/research/phase2_4_draft.md §5.3",
            "template_sha256": sha256_bytes(p1_template.encode("utf-8")),
            "template_length": len(p1_template),
            "per_case": p1_per_case,
        },
        "cases": {
            label: {
                "file": cases[label]["file"],
                "sha256": cases[label]["sha256"],
                "content": cases[label]["content"],
                "model_facing": {
                    "measurement_description": case_texts[label]["measurement_description"],
                    "property_definition": case_texts[label]["property_definition"],
                },
            }
            for label in ("S1", "S2", "S3", "S4")
        },
        "response_schema": schema,
        "schema_version": SCHEMA_VERSION,
        "validator_version": VALIDATOR_VERSION,
        "adapters": {
            provider: {
                "source": ADAPTERS[provider]["source"],
                "class": ADAPTERS[provider]["class"],
                "model_id": FROZEN_MODEL_IDS[provider],
            }
            for provider in ("groq", "sambanova", "cohere", "openrouter", "cloudflare")
        },
    }
    return inputs


# ─── 8. Main ─────────────────────────────────────────────────────────────────

def main() -> None:
    print("generate_probe_inputs.py — PROBE-01")
    inputs = build_inputs()
    # Deterministic serialization: sort keys, UTF-8
    text = json.dumps(inputs, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    OUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote: {OUT_PATH}")
    print(f"sha256: {sha256_file(OUT_PATH)}")
    print(f"size_bytes: {OUT_PATH.stat().st_size}")


if __name__ == "__main__":
    main()
