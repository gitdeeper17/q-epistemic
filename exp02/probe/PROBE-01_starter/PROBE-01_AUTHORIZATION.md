# PROBE-01 Authorization

**Project owner:** ______________________________  
**Date:** ______________________________  
**Decision:** ☐ AUTHORIZE  ☐ DO NOT AUTHORIZE

I authorize PROBE-01 only after the plan, manifest, exact prompt/case inputs,
schema, and provider adapters have been finalized and their hashes recorded.

Authorized scope:
- Maximum 25 calls as listed in `probe_manifest.json`.
- Provider-level separation; no stratum merging.
- No retries, substitutions, extra calls, or protocol modifications.
- Preserve raw responses and record schema validation, latency, and errors.
- No statistical inference and no C-1/C-2/C-3 accuracy claims.

Not authorized:
- ATTEMPT-03.
- Any call beyond the 25 manifest entries.
- Any paid call unless separately approved in writing.
- Any change to locked protocol files.

**Owner signature:** ______________________________
