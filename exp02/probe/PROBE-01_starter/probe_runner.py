"""
PROBE-01 runner scaffold.

INTENTIONALLY FAILS CLOSED until provider adapters, prompt/case inputs, and schema
are supplied. It does not contain credentials or guessed endpoint formats.
Do not use this scaffold to send calls until all TODOs are resolved and reviewed.
"""
import json
from pathlib import Path

MANIFEST = Path("probe_manifest.json")
INPUTS = Path("probe_inputs.json")  # must contain exact P1, S1-S4, and JSON Schema
OUT = Path("exp01/probe/results/PROBE-01_results.jsonl")

def preflight():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if m.get("status") != "AUTHORIZED":
        raise SystemExit("STOP: manifest status is not AUTHORIZED.")
    if not INPUTS.exists():
        raise SystemExit("STOP: probe_inputs.json is missing.")
    data = json.loads(INPUTS.read_text(encoding="utf-8"))
    required = {"P1", "cases", "response_schema", "schema_version", "adapters"}
    missing = required - set(data)
    if missing:
        raise SystemExit(f"STOP: missing probe input fields: {sorted(missing)}")
    if set(data["cases"]) != {"S1", "S2", "S3", "S4"}:
        raise SystemExit("STOP: cases must define exactly S1, S2, S3, S4.")
    if len(m["calls"]) != 25:
        raise SystemExit("STOP: manifest must contain exactly 25 calls.")
    if any(not c.get("probe_only") or not c.get("not_attempt_03") for c in m["calls"]):
        raise SystemExit("STOP: probe-only tags missing.")
    return m, data

def call_provider(call, inputs):
    # TODO: implement and independently test provider-specific adapters.
    # Do not assume all five providers share the same API request/response shape.
    # Read secrets from environment variables; never write them to result records.
    raise NotImplementedError(
        f"No verified adapter configured for provider={call['provider']}"
    )

def validate_schema(response_object, schema, schema_version):
    # TODO: pin a validator implementation/version and define which extracted
    # response object is validated. Do not validate a guessed wrapper shape.
    raise NotImplementedError("Exact schema validator is not configured.")

def main():
    manifest, inputs = preflight()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # Deliberately no network call until adapter/schema TODOs are resolved.
    for call in manifest["calls"]:
        call_provider(call, inputs)

if __name__ == "__main__":
    main()
