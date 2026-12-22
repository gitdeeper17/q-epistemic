# ATTEMPT-03 — Capacity Assessment

**Project:** Q-EPISTEMIC
**Version:** v0.0.1-dev
**Date:** 2026-12-22
**Status:** CAPACITY ASSESSMENT — no API calls — not authorized for execution
**Author:** Samir Baladi

---

## 1. Purpose

Measure the actual capacity of free API providers — without API calls — to determine whether a stratified ATTEMPT-03 is feasible.

**The question:** Is the stratified design feasible for free within current constraints, or is the path to a sufficient statistical sample not established?

---

## 2. Constraints

| Constraint | Value |
|---|---|
| API calls | None in this assessment |
| Protocol | Locked — not modified |
| ATTEMPT-03 | Not authorized |
| Cost | Zero |
| Authorization | Not granted for probes |

---

## 3. C1 — Capacity limits

### 3.1 Free tier — per provider

| # | Provider | Model | RPM | RPD | TPM | TPD | Monthly | Source |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | Groq | qwen/qwen3.8-27b | 10 | 100 | 8K | 200K | — | Official docs |
| 2 | Groq | gpt-oss-120b | 10 | 100 | 8K | 200K | — | Official docs |
| 3 | SambaNova | gpt-oss-120b | 60 | 12,000 | — | 20M | — | Official docs |
| 4 | SambaNova | gemma-4-31B-it | 60 | 12,000 | — | 20M | — | Official docs |
| 5 | Cohere | command-r-plus | 20 | ~33/day | — | — | 1,000 | Official docs |
| 6 | Cloudflare | llama-3.3-70b | — | 10K Neurons/day | — | — | — | Official docs |
| 7 | Cloudflare | qwen3.8-27b | — | 10K Neurons/day | — | — | — | Official docs |
| 8 | OpenRouter | :free | 20 | 50 | — | — | — | Official docs |
| 9 | Google | gemini-3.8-flash | 10 | — | — | — | 90 days | Official docs |

### 3.2 Free vs Developer

| Provider | Free | Developer | Our tier |
|---|---|---|---|
| Groq | 10 RPM / 100 RPD / 8K TPM | higher | Free |
| SambaNova | 60 RPM / 12,000 RPD | 20M TPD | Free |
| Cohere | 20 RPM / 1,000/month | 500 RPM | Trial |
| Cloudflare | 10K Neurons/day | $0.011/1K Neurons | Free |
| OpenRouter | 20 RPM / 50 RPD | 1,000 RPD | Free |
| Google | 10 RPM / 90 days | paid | Express |

---

## 4. C2 — Execution capacity

### 4.1 Formula

C = min(RPD, RPM × 1440, C_TPD, C_monthly)

### 4.2 Per-provider calculation

| # | Provider | Model | C (calls/day) | Limited by |
|---:|---|---|---:|---|
| 1 | Groq | qwen/qwen3.8-27b | 100 | RPD |
| 2 | Groq | gpt-oss-120b | 100 | RPD |
| 3 | SambaNova | gpt-oss-120b | 12,000 | RPD |
| 4 | Cohere | command-r-plus | 33 | 1,000/month |
| 5 | Cloudflare | llama-3.3-70b | ~10 | Neurons |
| 6 | OpenRouter | :free | 50 | RPD |
| 7 | Google | gemini-3.8-flash | undefined | 90 days |

### 4.3 Total daily capacity

| Provider | C (calls/day) |
|---|---:|
| Groq | 100 |
| SambaNova | 12,000 |
| Cohere | 33 |
| Cloudflare | ~10 |
| OpenRouter | 50 |
| Google | undefined |
| **Total** | **~12,193** |

---

## 5. C3 — Schema validity

### 5.1 Known data — ATTEMPT-02-RERUN

| Provider | schema_valid | slots | Rate |
|---|---:|---:|---:|
| Groq | 3 | 24 | 12.5% |
| Google | 1 | 24 | 4.2% |
| OpenAI | 0 | 24 | 0% |
| Anthropic | 0 | 24 | 0% |
| Mistral | 0 | 24 | 0% |
| **Total** | **4** | **120** | **3.33%** |

### 5.2 Non-distribution rule

The overall rate p̂ = 3.33% is not distributed across the 5 models. The known rates are:

- Groq: 12.5% (3/24)
- Google: 4.2% (1/24)
- OpenAI, Anthropic, Mistral: 0% (account-level failure — not model failure)

### 5.3 Measured vs unmeasured

| Model | Measured | Rate |
|---|---|---|
| Groq qwen/qwen3.8-27b | Yes | 12.5% |
| Google gemini-4-hydrogen | Yes | 4.2% |
| SambaNova gpt-oss-120b | No | — |
| Cohere command-r-plus | No | — |
| Cloudflare llama-3.3-70b | No | — |
| OpenRouter :free | No | — |
| Google gemini-3.8-flash | No | — |

**Result:** 4 of 5 providers — schema_valid unmeasured.

---

## 6. C4 — Independent sample size

### 6.1 Four distinct numbers

| # | Number | Definition | ATTEMPT-02-RERUN |
|---:|---|---|---:|
| 1 | API calls | Number of calls | 120 |
| 2 | Valid responses | schema_valid | 4 |
| 3 | Independent units | Independent units | 4 |
| 4 | Comparisons | Statistical comparisons | ? |

### 6.2 Scenarios — based on schema_valid

#### Scenario 1 — same rate as ATTEMPT-02-RERUN (3.33%)

| Provider | slots | schema_valid |
|---|---:|---:|
| Groq | 100 | 3.33 |
| SambaNova | 12,000 | 400 |
| Cohere | 33 | 1.1 |
| Cloudflare | 10 | 0.33 |
| OpenRouter | 50 | 1.67 |
| **Total** | **12,193** | **~406** |

**Result:** n=406 — ≥ 400 — statistical analysis possible — SambaNova 98%.

#### Scenario 2 — Groq 12.5%, others 3.33%

| Provider | slots | schema_valid |
|---|---:|---:|
| Groq | 100 | 12.5 |
| SambaNova | 12,000 | 400 |
| Cohere | 33 | 1.1 |
| Cloudflare | 10 | 0.33 |
| OpenRouter | 50 | 1.67 |
| **Total** | **12,193** | **~416** |

**Result:** n=416 — ≥ 400 — statistical analysis possible.

#### Scenario 3 — schema_valid 1%

| Provider | slots | schema_valid |
|---|---:|---:|
| Groq | 100 | 1 |
| SambaNova | 12,000 | 120 |
| Cohere | 33 | 0.33 |
| Cloudflare | 10 | 0.1 |
| OpenRouter | 50 | 0.5 |
| **Total** | **12,193** | **~122** |

**Result:** n=122 — < 400 — statistical analysis not possible.

#### Scenario 4 — schema_valid 10%

| Provider | slots | schema_valid |
|---|---:|---:|
| Groq | 100 | 10 |
| SambaNova | 12,000 | 1,200 |
| Cohere | 33 | 3.3 |
| Cloudflare | 10 | 1 |
| OpenRouter | 50 | 5 |
| **Total** | **12,193** | **~1,219** |

**Result:** n=1,219 — ≥ 400 — statistical analysis possible.

### 6.3 Unknowns

| Model | Status |
|---|---|
| SambaNova schema_valid | Unmeasured |
| Cohere schema_valid | Unmeasured |
| Cloudflare schema_valid | Unmeasured |
| OpenRouter schema_valid | Unmeasured |
| Google schema_valid | Unmeasured |

**Result:** 4 of 5 — unmeasured — scenarios are based on assumptions.

---

## 7. Feasibility conclusion

### 7.1 The question

> Is the stratified design feasible for free within current constraints, or is the path to a sufficient statistical sample not established?

### 7.2 The answer

| Aspect | Verdict |
|---|---|
| Stratified design | Feasible — 5 providers — sufficient limits |
| Sufficient statistical sample | Not established — schema_valid unmeasured — scenarios vary |
| n=400 | Possible — scenarios 1, 2, 4 — not possible in scenario 3 |
| Cost | 0 — free |
| Protocol | Locked — not modified |
| ATTEMPT-03 | Not authorized |

### 7.3 Final verdict

**Stratified design — feasible for free** — **but:**

- **Sufficient statistical sample** — **not established** — because schema_valid is unmeasured
- **n=400** — **possible** — but depends on schema_valid
- **SambaNova 98%** — **unbalanced**
- **4 providers** — **schema_valid unmeasured**
- **Small probe** — **required** — to measure schema_valid — **but requires authorization**

---

## 8. Unresolved assumptions

| # | Assumption | Status |
|---:|---|---|
| 1 | schema_valid rate for SambaNova | Unmeasured |
| 2 | schema_valid rate for Cohere | Unmeasured |
| 3 | schema_valid rate for Cloudflare | Unmeasured |
| 4 | schema_valid rate for OpenRouter | Unmeasured |
| 5 | schema_valid rate for Google gemini-3.8-flash | Unmeasured |
| 6 | Google RPD limit | Undefined |
| 7 | Cloudflare tokens-per-call | Estimated |
| 8 | SambaNova monthly limit | Undefined |

---

## 9. Explicit authorization status

| Action | Status |
|---|---|
| API calls | NOT AUTHORIZED |
| Probe | NOT AUTHORIZED |
| Protocol amendment | NOT AUTHORIZED |
| ATTEMPT-03 | NOT AUTHORIZED |
| Deviation analysis | NOT AUTHORIZED |
| This assessment (no API calls) | AUTHORIZED |

---

## 10. Conclusion

**Stratified design** — feasible for free — within current constraints.

**Sufficient statistical sample** — **not established** — because schema_valid is unmeasured for 4 of 5 providers.

**Next step** — small probe — to measure schema_valid per model — **requires separate authorization**.

**ATTEMPT-03** — not authorized — this assessment does not authorize it.

---

**Document status:** CAPACITY ASSESSMENT — no API calls — not authorized for execution
**Next review:** after probe authorization
**Author:** Samir Baladi
**Date:** 2026-12-22
**Version:** 0.0.1-dev
