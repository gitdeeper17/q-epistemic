# PROBE-01 starter bundle

This is a prepared starter package, not an executable or authorized probe.

## Contents
- `PROBE_PLAN_v0.2.0.md` — probe scope, exclusions, stop rules, and preflight blockers.
- `probe_manifest.json` — 25-call allocation (5 providers × 5 calls).
- `PROBE-01_AUTHORIZATION.md` — unsigned owner authorization form.
- `probe_runner.py` — fail-closed scaffold; provider adapters and schema validation are intentionally unimplemented.

## Important technical cautions
- Five calls per provider cannot establish long-run RPD capacity or validate a 12,000/day claim.
- The exact P1 prompt, S1–S4 payloads, JSON Schema, and provider API adapters were not supplied.
- Provider APIs are not assumed to be interchangeable. Cohere and Cloudflare in particular
  may require distinct request/response handling.
- No API calls were made and no experimental results are present.
