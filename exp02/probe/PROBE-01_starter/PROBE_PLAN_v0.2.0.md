# PROBE-01 Plan — Q-EPISTEMIC v0.2.0

**Status:** DRAFT — NOT AUTHORIZED FOR EXECUTION  
**Date:** 2026-12-22  
**Scope:** Limited provider/model availability and response-schema feasibility probe.

## 1. Purpose
Collect up to 25 provider responses to characterize availability, HTTP/API failures,
latency, returned model identifiers, and response-schema validity.

## 2. Explicit exclusions
- This is not ATTEMPT-03.
- It is not a hypothesis test and supports no inferential or cross-provider accuracy claim.
- No stratum merging.
- No retries, substitutions, extra calls, seed changes, or locked-protocol edits.
- Probe observations must not be represented as C-1/C-2/C-3 accuracy results.

## 3. Frozen call allocation
Five provider/model configurations × five calls each. Per provider: S1, S2, S3, S4,
then a second S1 call. P1 only. The exact P1 text and exact S1–S4 case payloads
must be attached and hashed before authorization. The manifest records the allocation,
not the full prompt content.

## 4. Required preflight inputs — currently unresolved
1. Exact P1 prompt text and its SHA-256.
2. Canonical S1–S4 case definitions/payloads and their source/version hashes.
3. Exact JSON Schema and validator version.
4. Verified endpoint, API version, authentication environment-variable name,
   request format, and response extraction rule for each provider.
5. Confirmation that each named model ID is currently callable and the probe is
   within the applicable provider terms, quotas, and cost limits.

Do not infer these values from model names. Do not put API keys in files.

## 5. Recorded fields
Call ID, provider, requested model, returned model, stratum, case, prompt ID,
repeat, UTC start, latency, HTTP/API status, schema-valid boolean, validation error,
rate-limit headers (allowlisted only), raw response, and error category.

Never persist authorization headers, API keys, or other secrets. Preserve the raw
response body after secret redaction only if the provider can echo sensitive input;
otherwise preserve the exact body and restrict file access.

## 6. Stopping rules
Stop the probe on model substitution, unexpected billing, missing/invalid endpoint
configuration, authentication failure, provider policy/terms concern, or any need
for a retry. Record the stop; do not silently replace a call.

## 7. Interpretation
Report per-provider descriptive counts only (valid/attempted, errors, latency).
With five calls per provider, rates are exploratory operational observations,
not reliable estimates of long-run capacity or quality. A 25-call probe cannot
verify a 12,000 RPD quota. Quota claims require authoritative current provider
documentation or a separately authorized rate-limit test.

## 8. Authorization
Execution remains blocked until the project owner signs the authorization and
all preflight inputs above are frozen and hashed.
