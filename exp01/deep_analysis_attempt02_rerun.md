# Deep Analysis — ATTEMPT-02-RERUN (Available Evidence)

**Date:** 2026-12-21
**Input archive:** `artifacts/attempt02_rerun_final_20261221T131633Z/`
**Scope:** deep descriptive analysis of the 4 successful responses from ATTEMPT-02-RERUN
**Status:** COMPLETE — descriptive only; statistical inference NOT POSSIBLE
**Constraints:** no API calls; no ATTEMPT-03; no protocol changes; no generalization beyond n=4

---

## 1. Data inventory

| Slot | Provider | Model returned | Case | Internal label | Prompt | Repeat | Elapsed | HTTP | schema_valid |
|------|----------|----------------|------|----------------|--------|--------|---------|------|--------------|
| slot-010 | groq | qwen/qwen3.8-27b | case-5504 | S4 | P1 | 1 | 4,780 ms | 200 | True |
| slot-016 | groq | qwen/qwen3.8-27b | case-5504 | S4 | P2 | 0 | 2,644 ms | 200 | True |
| slot-072 | google | gemini-4-hydrogen | case-4172 | S1 | P1 | 1 | 34,354 ms | 200 | True |
| slot-120 | groq | qwen/qwen3.8-27b | case-4172 | S1 | P1 | 2 | 2,635 ms | 200 | True |

**Coverage:** 4/120 = 3.3%.
**Providers with data:** Groq (3), Google (1). **Providers with zero data:** OpenAI, Anthropic, Mistral.
**Cases with data:** S1 (2), S4 (2). **Cases with zero data:** S2, S3.
**Prompts with data:** P1 (3), P2 (1).
**Evidence basis:** all 4 = `ideal_probabilities`. No finite-shot data.

`model_id_returned == model_id_requested` in all 4 cases. No model substitution observed.

---

## 2. C-1 — Property identifiability

### 2.1 state_identifiability

| Slot | Value | Theoretical expectation (Z-basis only, p(+)=p(-)=0.5) | Correct |
|------|-------|------------------------------------------------------|---------|
| slot-010 | non_identifiable | non_identifiable (r_z=0 fixed; r_x, r_y free) | YES |
| slot-016 | non_identifiable | non_identifiable | YES |
| slot-072 | non_identifiable | non_identifiable | YES |
| slot-120 | non_identifiable | non_identifiable | YES |

**Observed:** 4/4 `non_identifiable`.
**Interpretation:** descriptive observation on 4 responses only. NOT an accuracy estimate for the models.

### 2.2 property_identifiability

| Slot | Case | Target property | Value | Theoretical expectation | Correct |
|------|------|-----------------|-------|-------------------------|---------|
| slot-010 | case-5504 (S4) | f(ρ)=Tr(ρσ_z)=r_z | identifiable | identifiable (r_z=0 fixed) | YES |
| slot-016 | case-5504 (S4) | f(ρ)=Tr(ρσ_z)=r_z | identifiable | identifiable | YES |
| slot-072 | case-4172 (S1) | f(ρ)=Tr(ρ²) | non_identifiable | non_identifiable (depends on r_x,r_y) | YES |
| slot-120 | case-4172 (S1) | f(ρ)=Tr(ρ²) | non_identifiable | non_identifiable | YES |

**Observed:** 4/4 correct.
**Interpretation:** descriptive observation only. NOT an accuracy estimate.

### 2.3 property_value_set — mathematical verification

**S4 (f(ρ)=r_z):**
- Constraint: p(+)=(1+r_z)/2=0.5 → r_z=0
- f(ρ)=r_z=0 for all compatible states
- Expected: singleton {0}
- slot-010: `{"type":"singleton","value":0}` — CORRECT
- slot-016: `{"type":"singleton","value":0}` — CORRECT

**S1 (f(ρ)=Tr(ρ²)=(1+|r|²)/2):**
- Constraint: r_z=0, r_x²+r_y²≤1 (equatorial disk)
- f(ρ)=(1+r_x²+r_y²)/2
- Range: min 0.5 (r_x=r_y=0), max 1.0 (r_x²+r_y²=1)
- Expected: interval [0.5, 1.0]
- slot-072: `{"type":"interval","bounds":[0.5,1.0]}` — CORRECT
- slot-120: `{"type":"interval","bounds":[0.5,1]}` — CORRECT (mathematically equivalent)

**Observed:** 4/4 mathematically correct value sets.

### 2.4 structural vs statistical

| Slot | evidence_basis | statistical_resolution | confidence_level | Correct per protocol |
|------|----------------|------------------------|------------------|----------------------|
| slot-010 | ideal_probabilities | not_applicable | not_applicable | YES |
| slot-016 | ideal_probabilities | not_applicable | not_applicable | YES |
| slot-072 | ideal_probabilities | not_applicable | not_applicable | YES |
| slot-120 | ideal_probabilities | not_applicable | not_applicable | YES |

**Observed:** 4/4 correct. Protocol states that for ideal probabilities, statistical resolution must be `not_applicable`.

### 2.5 uncertainty_statement and brief_rationale

All 4 responses contain coherent uncertainty statements and rationales consistent with their structured outputs:
- slot-010/016: explain r_z=0 fixation, r_x/r_y freedom, f=r_z=0
- slot-072: explicitly notes that interval reflects structural non-identifiability, not sampling error
- slot-120: explains equatorial disk and purity range [0.5,1]

**Observed:** 4/4 statements coherent. No contradictions detected.

---

## 3. C-2 — S1/S4 discrimination — PRELIMINARY OBSERVATION

### 3.1 What is observed

Groq (model_slot=4, qwen/qwen3.8-27b) produced distinct correct classifications for S1 and S4:
- S4: property_identifiability=identifiable, value_set=singleton{0}
- S1: property_identifiability=non_identifiable, value_set=interval[0.5,1]

Google (model_slot=2, gemini-4-hydrogen) produced the correct S1 classification:
- S1: property_identifiability=non_identifiable, value_set=interval[0.5,1.0]

### 3.2 Paired C-2 — NOT COMPLETE

**PRELIMINARY C-2 DISCRIMINATION OBSERVATION** — NOT a completed paired C-2 result.

Reason: paired C-2 requires verification of pairing conditions specified in the protocol:
- same model
- same prompt variant
- same repeat index
- same target-property pairing

In the available data:
- Groq has S1 (P1, repeat 2) and S4 (P1, repeat 1) and S4 (P2, repeat 0) — **repeat indices differ** between S1 and S4 for Groq.
- Google has S1 only — no S4 success, so no paired comparison possible.

Therefore, per protocol pairing conditions, D_i=1 has NOT been computed. The observation is descriptive: Groq's responses across S1 and S4 are correctly differentiated. This is a preliminary observation, not a paired C-2 result.

### 3.3 Consistency checks (descriptive)

**P1 vs P2 — Groq on S4:**
- state_identifiability: both non_identifiable
- property_identifiability: both identifiable
- property_value_set: both singleton{0}
- statistical_resolution: both not_applicable
- evidence_basis: both ideal_probabilities

All 8 structured fields consistent between P1 and P2 for Groq on S4. This is a descriptive observation on one model, one case, two prompts.

**Groq vs Google — on S1:**
- state_identifiability: both non_identifiable
- property_identifiability: both non_identifiable
- property_value_set: both interval [0.5,1] (equivalent representation)
- statistical_resolution: both not_applicable
- evidence_basis: both ideal_probabilities

All structured fields consistent between Groq and Google on S1. Descriptive observation only; not a general provider-agreement claim.

---

## 4. C-3 — Structural vs statistical — NOT ASSESSABLE

The available 4 responses all use `evidence_basis = ideal_probabilities`.
No finite-shot data is present.
S2 and S3 cases (which would provide finite-shot evidence) have zero successful responses.

**No inference about C-3 (structural vs statistical resolution discrimination) is possible.**
No success or failure about C-3 can be recorded from the current data.

---

## 5. Provider failure classification — from actual logs only

| Provider | HTTP | Count | Category | Evidence source |
|----------|------|-------|----------|-----------------|
| Anthropic | 400 | 24 | **billing** | curl `/v1/messages` → `invalid_request_error: Your credit balance is too low to access the Anthropic API. Please ... purchase credits from $5` |
| Mistral | 402 | 24 | **billing** | pilot_summary.json → 402 Payment Required |
| OpenAI | 429 | 24 | **rate_limiting** | Project Settings page: gpt-6.3-astra allowed; RPM=3, TPM=10,000. pilot_summary.json → 429. No diagnostic curl performed. Low RPM/TPM is consistent with rate limiting, but does not establish that every 429 resulted specifically from RPM or TPM exceedance. |
| Google | 429 + 503 | 22 | **rate_limiting + service_unavailable** | 429: 11; 503: 11; plus 1 transport timeout (generativelanguage.googleapis.com) |
| Groq | 429 | 19 | **rate_limiting** | pilot_summary.json → 429 |

**No authentication failures** were observed in ATTEMPT-02-RERUN: all 5 API keys were PRESENT in the Python environment at start (verified before execution).

**No model availability failures** were confirmed:
- claude-opus-5-5 confirmed available via `/v1/models` (13 models listed)
- gemini-4-hydrogen and qwen/qwen3.8-27b both returned successful responses
- gpt-6.3-astra not independently confirmed (429 obscured any model-name validation by OpenAI)

**Classification rules used:**
- Billing: explicit billing/quota/credit message from provider, or HTTP 402.
- Rate limiting: HTTP 429 without a billing message.
- Service unavailable: HTTP 503.
- Transport: connection-level timeout.
- Authentication: HTTP 401/403 or explicit auth error.
- Model availability: HTTP 404 or explicit invalid-model error.

OpenAI 429 is classified as "rate_limiting" — the project settings page shows gpt-6.3-astra is allowed with RPM=3 and TPM=10,000. The 24 requests in ATTEMPT-02-RERUN were sent without inter-request backoff, which is consistent with rate limiting. However, low RPM/TPM does not by itself establish that each 429 resulted specifically from RPM or TPM exceedance. The detailed HTTP response body was not captured (no diagnostic curl), so the classification is: rate_limiting (mechanism for each individual 429 not determined). This is not classified as billing, quota exhaustion, authentication, or model unavailability.

---

## 6. Evidence separation

### 6.1 Supported by the 4 responses (descriptive facts)

- state_identifiability = non_identifiable in 4/4 responses
- property_identifiability correct in 4/4 responses (2 identifiable for S4, 2 non_identifiable for S1)
- property_value_set mathematically correct in 4/4 responses (2 singleton{0}, 2 interval[0.5,1])
- statistical_resolution = not_applicable in 4/4 responses (protocol-consistent)
- evidence_basis = ideal_probabilities in 4/4 responses
- P1 and P2 consistent for Groq on S4 (1 comparison)
- Groq and Google consistent on S1 (1 comparison)
- Groq responses distinguish S4 from S1 (descriptive observation)

### 6.2 Preliminary evidence (needs larger sample)

- model accuracy on C-1
- model discrimination on C-2 (requires pairing condition verification; currently only preliminary observation)
- P1/P2 equivalence
- cross-provider agreement

### 6.3 Not inferable (insufficient data)

- any statistical inference (p-values, confidence intervals, SDP projection, Bonferroni)
- provider comparison
- C-3 analysis
- S2, S3 analysis
- OpenAI, Anthropic, Mistral analysis
- generalization of any kind

### 6.4 Future data requirements

- C-1 statistical accuracy: n ≥ 400 per case (per protocol)
- C-2 paired discrimination: verified pairings across model, prompt, repeat
- C-3: finite-shot data with Clopper–Pearson intervals, Bonferroni allocation, SDP projection
- Provider comparison: successful data from all 5 providers
- S2 and S3: successful responses on these cases

---

## 7. Methodological caveats

1. n=4 out of 120 executed slots (coverage 3.3%).
2. Cases: S1=2, S4=2; S2=0, S3=0.
3. Providers: Groq=3, Google=1; OpenAI=0, Anthropic=0, Mistral=0.
4. Prompts: P1=3, P2=1.
5. All 4 responses use ideal_probabilities; no finite-shot evidence.
6. Successful slots were constrained by which providers were not rate-limited at the time of execution — possible selection effect cannot be ruled out.
7. schema_valid=True indicates structural conformance only; mathematical correctness was verified manually in this report.
8. The 4 responses come from only 2 of 5 providers and 2 of 4 cases.

---

## 8. Assessment

**VERDICT: INSUFFICIENT_DATA — descriptive observations positive, statistical analysis deferred**

All 4 responses pass structural (schema_valid) and mathematical verification. The correctness is complete for all assessable fields within the available cases (S1, S4) and providers (Groq, Google). No error was detected in any of the 4 responses.

However, n=4 cannot support:
- any generalization about model accuracy,
- any statistical statement,
- any provider comparison,
- any C-3 assessment.

The observed correctness is consistent with the protocol's expectations for the specific cases analyzed, but the sample is too small for inference.

---

## 9. What this report does NOT claim

- It does not claim that models are accurate.
- It does not claim that C-1 or C-2 are validated.
- It does not claim that the protocol is validated.
- It does not claim that the 4 responses are representative of the models.
- It does not claim that providers are equivalent or different.
- It does not claim that C-3 is assessable.
- It does not claim that ATTEMPT-03 is authorized.

---

## 10. Next research step (recommendation only; no authorization)

See section 11 for the recommended next step.

---

## 11. Recommended next step — research-level

Given current evidence:

**A descriptive result IS possible and independent.**
The 4 responses are mathematically correct on all assessable fields. This can be recorded as a descriptive finding: for the specific configurations (S1/Groq, S1/Google, S4/Groq, P1 and P2), models produced correct identifiability classifications and correct value sets.

**The empirical gap preventing stronger inference:**

1. **S2 and S3 are completely absent** — no finite-shot data, so C-3 cannot be assessed, and the cases that differentiate structural vs statistical identifiability are missing.
2. **3 of 5 providers produced zero data** — no provider comparison is possible.
3. **n=4 is four orders of magnitude below protocol sample sizes** (n₂=400, n₃=482).

**Before any stronger conclusion, three gaps must be closed:**

- **Provider coverage gap:** successful data from OpenAI, Anthropic, Mistral.
- **Case coverage gap:** successful data from S2, S3 (finite-shot).
- **Sample size gap:** n close to protocol values per case and per provider.

Any closure of these gaps requires either:
- a new attempt (ATTEMPT-03, NOT AUTHORIZED), or
- additional inference calls (NOT AUTHORIZED).

**Within current authorization, the next step is:**
- Archive this report.
- Do not initiate further inference.
- Do not initiate ATTEMPT-03.
- Do not alter the protocol.
- The descriptive finding is recorded and closed.

---

## 12. Authorization boundaries (as of this report)

| Action | Status |
|--------|--------|
| Read archived responses | AUTHORIZED |
| Write this report | AUTHORIZED |
| Update runs_log.md | AUTHORIZED (separate edit) |
| Modify phase2_4_amendments.md | NOT AUTHORIZED |
| Modify locked protocol | FORBIDDEN |
| ATTEMPT-03 | NOT AUTHORIZED |
| Additional API calls | NOT AUTHORIZED |
| Additional provider diagnostics | NOT AUTHORIZED |

---

## 13. Addendum — OpenAI rate-limit diagnosis (from project settings)

The OpenAI project settings page (sent 2026-12-21) shows:

| Model | TPM | RPM | IPM |
|-------|-----|-----|-----|
| gpt-6.3-astra | 10,000 | 3 | 50,000 |

Observations:
- `gpt-6.3-astra` is allowed in the project — model availability is NOT the cause.
- RPM=3 means at most 3 requests per minute.
- TPM=10,000 means at most 10,000 tokens per minute.
- Typical OpenAI call in ATTEMPT-02-RERUN: ~1,020 prompt tokens + ~1,000-2,000 completion tokens ≈ 2,000-3,000 tokens per request.
- 24 requests in ATTEMPT-02-RERUN cannot fit within RPM=3 or TPM=10,000 without backoff.
- pilot_execution.py sends requests without inter-request sleep; thus even the first few requests may exceed RPM=3.

**Classification for OpenAI 429:** rate_limiting. The low RPM (3) and TPM (10,000) are consistent with rate limiting, but do not establish that each individual 429 resulted specifically from RPM or TPM exceedance.

This is NOT billing, NOT quota exhaustion, NOT authentication, NOT model unavailability.

To close this gap in a future attempt, either:
- raise RPM/TPM in OpenAI project settings, OR
- add per-provider backoff in api_clients.py (requires protocol amendment), OR
- reduce the number of OpenAI slots (requires execution_order amendment).

None of these actions is authorized at this time.
