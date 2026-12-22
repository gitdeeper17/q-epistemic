# ATTEMPT-03 — Capacity Assessment

**Project:** Q-EPISTEMIC
**Version:** v0.0.2-dev
**Date:** 2026-12-22
**Status:** CORRECTED ASSESSMENT — PENDING REVIEW — NO API CALLS
**Amendment:** 001
**Authorization:** No execution authorization granted by this document.

---

## 1. Purpose

Assess the documented and potentially available free-tier capacity of API providers for a stratified ATTEMPT-03.

This assessment distinguishes documented provider limits from operationally verified capacity and statistically usable independent observations.

**Central question:** Is a sufficient statistical sample demonstrably achievable under the current free-tier constraints?

**Current answer:** Not established.

---

## 2. Constraints

| Constraint | Status |
|---|---|
| API calls in this assessment | None |
| Protocol | Amendment 001 — pending validation |
| ATTEMPT-03 | Not authorized |
| PROBE-01 | Not authorized |
| Cost | Zero-cost requirement |
| Original protocol | Preserved |
| Strata A/B/C | Preserved |

This assessment does not authorize API calls, probes, or experimental execution.

---

## 3. Documentary capacity

### 3.1 Provider and model inventory

The following values are historical documentary estimates from the previous assessment. They have not all been independently reverified in this revision.

| Provider | Model | Reported limit | Unit | Status |
|---|---|---:|---|---|
| Groq | qwen/qwen3.8-27b | 100 | RPD | Documentary claim — pending source verification |
| SambaNova | gpt-oss-120b | 12,000 | RPD | Documentary claim — operationally unverified |
| Cohere | command-r-plus | 1,000 | Monthly calls | Documentary claim — pending source verification |
| Cloudflare | llama-3.3-70b | 10,000 | Neurons/day | Call capacity unknown |
| OpenRouter | meta-llama/llama-3.3-70b:free | 50 | RPD | Documentary claim — pending source verification |

The following models appeared in the earlier capacity inventory but are not included in the current five-model Amendment 001 mapping:

- Groq / gpt-oss-120b
- SambaNova / gemma-4-31B-it
- Google / gemini-3.8-flash

They are excluded from the current PROBE-01 candidate set unless separately authorized and formally added to the applicable mapping.

Google's previously reported 90-day access period is not an RPD value and cannot be converted into a daily call limit.

### 3.2 Free-tier interpretation

A published free-tier limit does not establish that the limit is available to this project under its actual account, region, model, or service conditions.

Monthly limits must remain monthly limits unless a documented billing-period conversion is explicitly stated.

Cloudflare's Neurons allowance must not be interpreted as a number of API calls without measured or documented Neurons consumption per request.

---

## 4. Capacity calculation

### 4.1 Correct dimensional treatment

The previous formula:

`C = min(RPD, RPM × 1440, C_TPD, C_monthly)`

is dimensionally invalid because it directly compares calls, tokens, and monthly limits.

A corrected theoretical call-capacity expression is:

`C_calls/day = min(RPD, RPM × 1440, TPD / T_avg_per_call, M_calls / D_period)`

Only applicable, known constraints may be included.

Where:

- `RPD` = documented requests per day.
- `RPM` = documented requests per minute.
- `TPD` = documented tokens per day.
- `T_avg_per_call` = average total tokens consumed per request.
- `M_calls` = monthly request allowance.
- `D_period` = number of days in the applicable billing period.

The token constraint is usable only when the relevant token allowance and average token consumption are known.

A monthly limit is not a guaranteed daily allowance. Its daily equivalent is an average planning estimate only.

### 4.2 Provider-specific interpretation

| Provider | Documentary information | Theoretical daily calls | Operational status |
|---|---|---:|---|
| Groq | 100 RPD reported | 100, subject to other limits | Not verified by this assessment |
| SambaNova | 12,000 RPD reported | 12,000, subject to other limits | Not verified by probe |
| Cohere | 1,000 monthly calls reported | Approx. 33/day over 30 days, as an average only | Not verified |
| Cloudflare | 10,000 Neurons/day reported | UNKNOWN | Neurons per request unknown |
| OpenRouter | 50 RPD reported | 50, subject to other limits | Not verified |

### 4.3 Historical aggregate estimate

The previous assessment reported:

`100 + 12,000 + 33 + 10 + 50 = approximately 12,193 calls/day`

This figure is retained only as a historical estimate.

It is **not accepted as verified total capacity**, because:

1. SambaNova's operational capacity has not been verified.
2. Cloudflare's conversion from Neurons to calls is unknown.
3. Cohere's daily value is an average derived from a monthly allowance.
4. Provider limits may be subject to additional account and model restrictions.
5. Aggregated provider capacity does not establish a usable independent statistical sample.

**Current accepted aggregate capacity: UNKNOWN.**

---

## 5. Schema validity

### 5.1 Previous observations — ATTEMPT-02-RERUN

| Provider | Schema-valid responses | Slots | Observed rate |
|---|---:|---:|---:|
| Groq | 3 | 24 | 12.5% |
| Google | 1 | 24 | 4.2% |
| OpenAI | 0 | 24 | 0% |
| Anthropic | 0 | 24 | 0% |
| Mistral | 0 | 24 | 0% |
| **Total** | **4** | **120** | **3.33%** |

These are observations from ATTEMPT-02-RERUN only.

The zero-valid results for OpenAI, Anthropic, and Mistral were classified as account-level failures in the previous assessment. They must not be interpreted as evidence of model-level schema failure.

### 5.2 Non-distribution rule

The aggregate observed rate:

`4/120 = 3.33%`

must not be applied to other providers or models.

Known previous observations:

- Groq: 3/24 = 12.5%.
- Google: 1/24 = approximately 4.2%.
- Other providers in the previous attempt: zero valid responses, classified as account-level failures.

Current schema-validity rates for the new candidate models remain UNKNOWN unless measured in an authorized test.

### 5.3 Candidate model measurement status

| Candidate | Previous schema-valid measurement |
|---|---|
| Groq qwen/qwen3.8-27b | Historical observation available |
| SambaNova gpt-oss-120b | UNKNOWN |
| Cohere command-r-plus | UNKNOWN |
| Cloudflare llama-3.3-70b | UNKNOWN |
| OpenRouter :free | UNKNOWN |

The previous 3.33% aggregate rate is not a fixed parameter and is not a validated prediction for these candidates.

---

## 6. Independent sample size

### 6.1 Four distinct quantities

| Quantity | Definition | ATTEMPT-02-RERUN |
|---|---|---:|
| API calls | Number of requests sent | 120 |
| Valid responses | Responses passing schema validation | 4 |
| Independent units | Units justified as statistically independent | UNKNOWN |
| Comparisons | Statistical comparisons defined by the analysis | UNKNOWN |

The previous report's assignment of four independent units solely because four responses were schema-valid is not established.

A valid response is not automatically an independent statistical unit.

### 6.2 Independence requirement

The experimental slot is defined as:

`slot = model × case × prompt × repeat`

This identifies an experimental allocation.

It does not, by itself, establish statistical independence.

Before calculating an inferential sample size, the analysis must specify:

- The independent sampling unit.
- The dependence structure between repeated calls.
- Whether repeated observations from the same model and case are clustered.
- The treatment of provider-level and model-level effects.
- The exact estimand and comparison being evaluated.

Therefore:

`n_valid_responses ≠ n_independent_units`

unless the independence assumptions are explicitly justified.

### 6.3 Historical scenarios — invalidated as feasibility evidence

The previous scenarios applied assumed schema-valid rates to the estimated aggregate capacity of approximately 12,193 calls/day.

They produced historical estimates of approximately:

- 406 valid responses at an assumed 3.33%.
- 416 at an assumed provider-specific scenario.
- 122 at an assumed 1%.
- 1,219 at an assumed 10%.

These figures are retained as historical calculations only.

They are not accepted as forecasts or evidence of statistical feasibility because:

1. Aggregate capacity is not verified.
2. Schema-valid rates are unknown for most candidate providers.
3. Assumed rates cannot be generalized across providers.
4. Valid responses are not automatically independent units.
5. Cross-stratum pooling is not authorized by the current design.

**Current conclusion: n=400 feasibility is NOT ESTABLISHED.**

---

## 7. Capacity framework — three levels

| Level | Definition | Example | Current status |
|---|---|---|---|
| Documentary capacity | Limits stated in official provider documentation | Published RPD | Partially documented; source verification pending |
| Operational capacity | Capacity actually observed under the project's execution conditions | Successful requests and observed rate limits | Not established |
| Statistical capacity | Number of valid, justified independent units available for the intended analysis | n_eval | Not established |

**Mandatory interpretation rules:**

1. Documentary capacity does not imply operational capacity.
2. Operational capacity does not imply statistical capacity.
3. Successful API calls do not automatically produce schema-valid responses.
4. Schema-valid responses do not automatically constitute independent units.
5. Provider capacities must not be pooled to claim statistical sufficiency without a justified analysis design.

---

## 8. Feasibility conclusion

| Aspect | Current verdict |
|---|---|
| Free-tier provider candidates | Identified |
| Strata A/B/C | Retained |
| Documentary capacity | Partially documented |
| Operational capacity | Not established |
| Schema-validity for new candidates | Mostly unknown |
| Independent sample size | Not established |
| n=400 feasibility | Not established |
| Aggregate 12,193 calls/day | Historical estimate only |
| Zero-cost execution | Required; not yet demonstrated |
| ATTEMPT-03 | Not authorized |

### Final verdict

The stratified design remains a candidate research design.

However, the available evidence does not establish that the required independent statistical sample can be obtained under the current free-tier constraints.

A small operational probe could provide descriptive information about provider behavior and schema validity, but it requires separate authorization.

---

## 9. Unresolved assumptions

| # | Item | Status |
|---:|---|---|
| 1 | SambaNova schema-validity rate | UNKNOWN |
| 2 | Cohere schema-validity rate | UNKNOWN |
| 3 | Cloudflare schema-validity rate | UNKNOWN |
| 4 | OpenRouter schema-validity rate | UNKNOWN |
| 5 | Google gemini-3.8-flash schema-validity rate | UNKNOWN; excluded from current five-model mapping |
| 6 | Google RPD for the relevant configuration | UNKNOWN |
| 7 | Cloudflare Neurons consumed per request | UNKNOWN |
| 8 | SambaNova operational daily capacity | UNVERIFIED |
| 9 | Applicable monthly limits and account conditions | Require source verification |
| 10 | Statistical independence of repeated observations | NOT ESTABLISHED |
| 11 | Exact allocation of slots across models and cases | PENDING |

---

## 10. Authorization status

| Action | Status |
|---|---|
| Amendment 001 documentation | AUTHORIZED, as recorded in protocol_v0.2.0.md §4 |
| This capacity assessment | Authorized as a no-API-call assessment |
| API calls | NOT AUTHORIZED |
| PROBE-01 | NOT AUTHORIZED |
| ATTEMPT-03 | NOT AUTHORIZED |
| New protocol amendment | Not granted by this assessment |
| Execution authorization | Not granted by this assessment |

**Clarification:** The statement that this assessment does not authorize a protocol amendment or API execution does not revoke the previously recorded authorization of Amendment 001 itself.

---

## 11. Next steps

1. Review this corrected assessment.
2. Verify provider documentation and record dated source references.
3. Reconcile the candidate model inventory with `provider_model_mapping.json`.
4. Resolve slot allocation and independence definitions.
5. Update the amendment validation report without marking unverified conditions as complete.
6. Compute final SHA-256 values after all document changes.
7. Obtain separate explicit authorization before any PROBE-01 API calls.

---

**Document status:** CORRECTED ASSESSMENT — PENDING REVIEW
**API calls performed:** None
**PROBE-01 authorization:** Not granted
**ATTEMPT-03 authorization:** Not granted
**Date:** 2026-12-22
**Version:** 0.0.2-dev
