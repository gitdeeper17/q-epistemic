# PROBE-02 Authorization

**Project owner:** ______________________________
**Date:** ______________________________
**Decision:** ☐ AUTHORIZE  ☐ DO NOT AUTHORIZE

I authorize PROBE-02 (complementary probe) only after the manifest, inputs,
schema, and provider adapters are frozen and their hashes recorded.

**Authorized scope:**
- Maximum 10 calls as listed in `probe_manifest_02.json`.
- Providers: Cloudflare (5 calls) + Groq (5 calls, 12s throttle).
- Provider-level separation; no stratum merging.
- No retries, substitutions, extra calls, or protocol modifications.
- Preserve raw responses; record schema validation, latency, and errors.
- No statistical inference; no C-1/C-2/C-3 accuracy claims.
- No inference of epistemic accuracy from schema_valid.

**Not authorized:**
- ATTEMPT-03.
- Any call beyond the 10 manifest entries.
- Any paid call unless separately approved in writing.
- Any change to locked protocol files.
- Any modification to PROBE-01 results or reports.

**Owner signature:** ______________________________
