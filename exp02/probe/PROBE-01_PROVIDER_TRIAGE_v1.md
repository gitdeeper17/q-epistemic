# PROBE-01 Provider Triage (`v1`) — Failure Root-Cause Analysis

- **Project:** Q-EPISTEMIC
- **Artifact Path:** `exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md`
- **Status:** **PILOT / EXPLORATORY** — diagnosis only, no re-execution
- **Source:** `exp02/probe/results/PROBE-01_results.jsonl` (attempt 2 only, 25 records)
- **Constraint:** Raw error logs only; no changes to `validate_schema_probe01`; no re-runs
- **Companion reports:**
  - `exp02/probe/PROBE-01_REPORT_v1.md` (epistemic audit)
  - `exp02/probe/results/PROBE-01_results_attempt1_keyerror.jsonl` (archived attempt 1)

---

## 1. Executive Summary

Five providers were executed; **Cloudflare was the only provider with 5/5 HTTP 200**. The other four providers failed with **provider-side HTTP 4xx**. **No transport errors** occurred in attempt 2.

| Provider | Calls | HTTP 200 | HTTP 4xx | Schema valid | Root cause |
|---|---:|---:|---:|---:|---|
| **Cloudflare** | 5 | 5 | 0 | 4 | — (working) |
| **Groq** | 5 | 1 | 4 | 1 | Rate limit (OTPM) |
| **SambaNova** | 5 | 0 | 5 | 0 | Billing (402) + demand (429) |
| **Cohere** | 5 | 0 | 5 | 0 | Model removed (404) |
| **OpenRouter** | 5 | 0 | 5 | 0 | Invalid model ID (400) |

**All four failures are provider-side, not harness-side.**

---

## 2. Per-Provider Diagnosis

### 2.1 Cohere — 404: Model removed

**HTTP pattern:** 5 × 404

**Raw error (call 11):**
> `"model 'command-r-plus' was removed on September 15, 2025. See https://docs.cohere.com/docs/models#command for a list of models you can use instead."`

**Root cause:** The model ID `command-r-plus` was **removed by Cohere on 2025-09-15**. Current protocol mapping still references the removed model.

**Actionable fix:** Replace `command-r-plus` with a current Cohere model ID (e.g., from the `command` family list at https://docs.cohere.com/docs/models#command). Requires update to `provider_model_mapping.json` and `probe_manifest.json`.

**Requires decision:** **YES** — this modifies the locked protocol.
- Options: (a) **amend** the model ID via a new amendment, or (b) **exclude** Cohere from PROBE-02.

**Recommended:** (b) exclude Cohere from PROBE-02 unless an amendment is authorized; document the 404 as evidence in the protocol record.

---

### 2.2 Groq — 429: OTPM rate limit

**HTTP pattern:** 4 × 429 + 1 × 200

**Raw error (call 2):**
> `"Rate limit reached for model 'qwen/qwen3.8-27b' ... on output tokens per minute (OTPM): Limit 1000, Used 986, Requested 203. Please try again in 11.34s. Need more tokens? Upgrade to Dev Tier today ..."`

**Root cause:** **Output tokens per minute (OTPM)** limit reached. Limit = **1000 OTPM**. Current usage = **986**. Requested = **203**. Required wait = **~11.34s** between calls.

**Actionable fix:**
- (a) **Throttle**: insert `time.sleep(12)` between calls → 25 calls ≈ 5 minutes.
- (b) **Reduce `max_tokens`** → risks truncation.
- (c) **Upgrade to Dev Tier** → costs money (not zero-cost).

**Requires decision:** **YES** — throttling modifies the runner; Dev Tier modifies the cost constraint.
- Options: (a) throttle (12s) — **recommended**; (b) reduce tokens; (c) upgrade tier — **rejected (violates zero-cost)**.

**Recommended:** (a) throttle 12s between calls. Requires a **documented amendment** to `probe_runner.py` (timing only — no protocol or model change).

---

### 2.3 OpenRouter — 400: Invalid model ID

**HTTP pattern:** 5 × 400

**Raw error (call 16):**
> `"meta-llama/llama-3.3-70b:free is not a valid model ID"`

**Root cause:** The `:free` suffix is **not a valid OpenRouter model identifier**. The protocol mapping uses `meta-llama/llama-3.3-70b:free`.

**Actionable fix:** Update the model ID to a valid OpenRouter identifier (e.g., `meta-llama/llama-3.3-70b-instruct` — exact ID requires verification from the OpenRouter model catalog).

**Requires decision:** **YES** — modifies the locked protocol.
- Options: (a) **amend** the model ID, or (b) **exclude** OpenRouter from PROBE-02.

**Recommended:** (b) exclude OpenRouter from PROBE-02 unless an amendment is authorized. If an amendment is preferred, use only an ID that is **verified against the current OpenRouter catalog** before commit.

---

### 2.4 SambaNova — 402 (billing) + 429 (demand)

**HTTP pattern:** 4 × 402 + 1 × 429

**Raw error (call 7, 402):**
> `{"error": {"code": "PAYMENT_METHOD_REQUIRED", "message": "A payment method is required. Add one at https://cloud.sambanova.ai/plans/billing to continue.", "balance_units": 0}}`

**Raw error (call 6, 429):**
> `{"error": {"message": "gpt-120b-8k is currently experiencing high demand. Please try again later!"}}`

**Root cause:**
- **4 × 402:** `PAYMENT_METHOD_REQUIRED` — account has **0 balance units** — needs a payment method added (via Cloud SambaNova billing).
- **1 × 429:** `high demand` — transient provider-side load — not a user-specific limit.

**Actionable fix:**
- Add a payment method to the SambaNova account (Cloud SambaNova billing portal).
- Retry later for the transient 429.

**Requires decision:** **YES** — adding a payment method introduces **non-zero cost risk**, contradicting the zero-cost constraint.
- Options: (a) add payment method (cost risk), or (b) **exclude** SambaNova from PROBE-02 (preserve zero-cost).

**Recommended:** (b) exclude SambaNova from PROBE-02. If zero-cost is later relaxed, (a) becomes possible.

---

## 3. Cross-Cutting Notes

- **Transport layer:** 0 `TRANSPORT_ERROR` in attempt 2. All failures are **HTTP-layer**.
- **`validate_schema_probe01`:** untouched. Cloudflare's 4 schema-valid + 1 schema-mismatch remain the only schema-level observations.
- **Quarantine separation:** all 4xx errors were classified as `HTTP_NON_200` (quarantine); none were counted as `is_epistemic_failure = true`.
- **No model substitution** occurred: requested model IDs were sent verbatim; provider error responses are preserved in `raw_json`.

---

## 4. Decision Summary (for project owner)

| Provider | Recommended action | Rationale |
|---|---|---|
| **Cloudflare** | **Continue** | 5/5 HTTP 200; 4/5 schema_valid |
| **Groq** | **Continue with 12s throttle** | 429 is OTPM; throttle within zero-cost |
| **Cohere** | **Exclude from PROBE-02** | Model removed 2025-09-15; amendment would require a new ID |
| **OpenRouter** | **Exclude from PROBE-02** | `:free` suffix invalid; amendment would require verified ID |
| **SambaNova** | **Exclude from PROBE-02** | 402 billing; adding payment violates zero-cost |

**Net for PROBE-02 (if authorized):** Cloudflare + Groq (throttled) = 2 working providers.

---

## 5. What This Triage Does NOT Do

- Does **not** modify `validate_schema_probe01`.
- Does **not** re-execute any provider.
- Does **not** modify `probe_manifest.json`, `provider_model_mapping.json`, or `phase2_4_draft.md`.
- Does **not** claim any provider is permanently unusable — only that its attempt-2 behavior is diagnosed.
- Does **not** convert Cloudflare's schema-valid responses into epistemic accuracy claims (see `PROBE-01_REPORT_v1.md`).

---

## 6. Artifacts

- `exp02/probe/results/PROBE-01_results.jsonl` — attempt 2, 25 records
- `exp02/probe/results/PROBE-01_results_attempt1_keyerror.jsonl` — attempt 1, archived
- `exp02/probe/results/PROBE-01_results_v1_success.jsonl` — v1 snapshot (attempt 2 only)
- `exp02/probe/results/PROBE-01_summary.json` — aggregate summary (attempt 2)
- `exp02/probe/PROBE-01_REPORT_v1.md` — epistemic audit report
- `exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md` — **this file**

---

## 7. Non-Claims

- This triage does **not** assert that any excluded provider is permanently unusable.
- This triage does **not** assert any amendment is authorized.
- This triage does **not** merge schema validity with epistemic accuracy.
- This triage does **not** re-execute providers.
