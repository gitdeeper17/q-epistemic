# ATTEMPT-03 — Design Review

**Project:** Q-EPISTEMIC
**Version:** v0.0.1-dev
**Date:** 2026-12-22
**Status:** DESIGN REVIEW — not authorized for execution
**Author:** Samir Baladi

---

## 1. Executive summary

**Question:** Can a zero-cost experiment be built that preserves scientific comparison validity and produces additional useful data?

**Short answer:** **Conditionally yes** — under a **stratified design** that keeps strata separate, **does not merge** results across providers, and **does not assume** a fixed `schema_valid` rate.

**What this review does NOT do:**
- It does not modify the locked protocol.
- It does not authorize ATTEMPT-03.
- It does not propose a 12,000-call run.
- It does not treat n=400 as a guarantee.

**What this review does:**
- It corrects three methodological errors in the previous design proposal.
- It calculates capacity independently per provider.
- It proposes a stratified design (Strata A, B, C).
- It specifies validity conditions for any future analysis.
- It identifies what requires new authorization.

---

## 2. Question

> Can a zero-cost ATTEMPT-03 be built that (a) preserves scientific comparison validity, (b) produces additional useful data, and (c) does not require protocol amendment before deviation analysis?

---

## 3. Constraints

| Constraint | Value |
|---|---|
| Cost | Zero |
| Protocol | Not modified before deviation analysis |
| Original models | Priority to preserve |
| Alternative models | Separate experimental layer |
| Providers | Per actual readiness |
| Calls | Determined after capacity calculation |
| Analysis | Stratified |
| Authorization | Not granted for ATTEMPT-03 |
| Amendment | Not authorized |

---

## 4. Provider readiness — actual capacity

### 4.1 Free providers — confirmed capacity

| # | Provider | RPM | RPD | TPM | TPD | Models | Notes |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | **Groq** | 10 | 100 | 8K | 200K | `qwen/qwen3.8-27b`, `gpt-oss-120b` | ✅ **original model** |
| 2 | **SambaNova** | 60 | 12,000 | — | 20M | `gpt-oss-120b`, `gemma-4-31B-it` | ✅ free tier |
| 3 | **Cohere** | 20 | 1,000/month | — | — | `command-r-plus` | ~33/day |
| 4 | **Cloudflare** | — | 10,000 Neurons/day | — | — | `llama-3.3-70b`, `qwen3.8-27b` | ~10/day |
| 5 | **OpenRouter** | 20 | 50 | — | — | `:free` models | 50/day |
| 6 | **Google Gemini** | 10 | — | — | — | `gemini-3.8-flash` | 90-day Express Mode |

### 4.2 Providers — excluded (paid / card required)

| Provider | Reason |
|---|---|
| OpenAI | Paid |
| Anthropic | Paid |
| Mistral | Paid |
| Cerebras | Trial credit — card required |
| Together AI | Trial credit — card required |
| Fireworks AI | Trial credit — card required |

---

## 5. Capacity calculation — correcting the errors

### 5.1 Error 1 — `12,000 × 0.04 = 480`

**The error:** assumes a fixed `schema_valid` rate of 4%.

**The correction:** the 4% rate is derived from a single limited previous run (4 schema_valid from 120 slots). It is **not** a guaranteed rate for new models or new providers. **The rate must be measured per model, per provider, per stratum.**

**Implication:** we cannot plan 12,000 calls expecting 480 schema_valid. We must measure the rate first, then decide whether more calls are useful.

### 5.2 Error 2 — SambaNova 98% dominance

**The error:** treating 12,000 SambaNova calls as if they were equivalent to a balanced 5-provider sample.

**The correction:** if SambaNova provides 98% of the data, the result is primarily an assessment of SambaNova's behaviour, not a balanced assessment across five providers.

**Implication:** the design must be **stratified** — each stratum retains its identity and its source. Results are **not merged** automatically.

### 5.3 Error 3 — `n=400` is not a guarantee

**The error:** treating n=400 as if it guaranteed valid statistical analysis.

**The correction:** validity of analysis depends on:
- **unit of statistical independence** (e.g. slot vs. case vs. prompt)
- **design of comparisons** (paired, unpaired, stratified)
- **effect size**
- **variance**
- **multiple-testing correction**

**Implication:** n=400 is necessary for some analyses, not sufficient for all. The analysis plan must specify what n=400 is sufficient for and what it is not.

### 5.4 The four independent calculations required

| # | Calculation | Status |
|---|---|---|
| 1 | Actual daily limit per model and per account | ⏳ **to be measured** |
| 2 | Actual calls possible during the defined period | ⏳ **to be measured** |
| 3 | Observed `schema_valid` rate per model | ⏳ **to be measured** |
| 4 | Independent sample size after accounting for repeat structure | ⏳ **to be calculated** |

**No assumption of 480 is adopted as an operational fact.**

---

## 6. Stratified design — the proposed direction

### 6.1 Three strata — kept separate

| Stratum | Content | Examples |
|---|---|---|
| **Stratum A** | Original models available free | `qwen/qwen3.8-27b` via Groq |
| **Stratum B** | Free alternative models | SambaNova `gpt-oss-120b`, Cohere `command-r-plus`, OpenRouter `:free` |
| **Stratum C** | Models requiring a different execution interface | Cloudflare Workers AI |

### 6.2 Stratum rules

| Rule | Description |
|---|---|
| Identity | Each stratum retains its identity and source |
| No merge | Results are **not merged** automatically |
| Separate analysis | Each stratum analysed separately |
| Separate reporting | Each stratum reported separately |
| No cross-stratum comparison | Comparisons across strata are **not** automatic |

### 6.3 What the stratification prevents

| Risk | Prevention |
|---|---|
| Provider dominance | SambaNova cannot dominate — its stratum is separate |
| Model substitution | Alternative models are in Stratum B — not mixed with A |
| Interface differences | Cloudflare is Stratum C — not mixed with A/B |
| Invalid cross-comparison | Strata are not compared automatically |
| n=400 illusion | Each stratum has its own n — not summed |

---

## 7. Validity conditions

Any future analysis must satisfy:

| # | Condition | Description |
|---|---|---|
| 1 | Unit of independence | Slot-level, case-level, or prompt-level — explicitly defined |
| 2 | Comparison design | Paired, unpaired, or stratified — explicitly defined |
| 3 | Effect size | Expected effect size — explicitly stated |
| 4 | Variance | Expected variance — explicitly stated |
| 5 | Multiple-testing | Correction — explicitly stated |
| 6 | Sufficient n | Per stratum, not total |
| 7 | Pre-registered analysis | Analysis plan — pre-registered before data |

**Without these, n=400 does not guarantee valid analysis.**

---

## 8. What this design does NOT do

- It does **not** modify the locked protocol.
- It does **not** authorize ATTEMPT-03.
- It does **not** propose a 12,000-call run.
- It does **not** treat n=400 as a guarantee.
- It does **not** merge results across providers.
- It does **not** substitute original models with free alternatives.
- It does **not** change the stratum composition after data collection.
- It does **not** compare strata automatically.
- It does **not** claim that zero-cost is sufficient.
- It does **not** claim that zero-cost is impossible.

---

## 9. Decision

| Decision | Status |
|---|---|
| SambaNova alone, 12K | ❌ NOT APPROVED |
| 5 providers, merged results | ❌ NOT APPROVED |
| 5 providers, stratified analysis | ✅ PREFERRED DIRECTION |
| Protocol amendment | ⏸️ NOT AUTHORIZED |
| Start ATTEMPT-03 | ⏸️ NOT AUTHORIZED |
| **ATTEMPT-03_DESIGN_REVIEW.md** | 📄 **THIS DOCUMENT** |

**The next step is this review, not protocol amendment.**

---

## 10. What this review has decided

| Question | Answer |
|---|---|
| Is zero-cost ATTEMPT-03 possible? | **Conditionally — with stratified design** |
| Can we preserve scientific validity? | **Yes — if validity conditions are met** |
| Can we produce additional useful data? | **Yes — if n per stratum is sufficient** |
| Do free limits make this impossible? | **No — but they limit the design** |
| Is SambaNova alone valid? | **No** |
| Is 5-provider merge valid? | **No** |
| Is 5-provider stratified valid? | **Yes — as direction** |
| Is protocol amendment needed? | **Not before deviation analysis** |
| Is ATTEMPT-03 authorized? | **No** |
| What is next? | **This review — then deviation analysis** |

---

## 11. Next steps

### 11.1 Immediate — no authorization required

| # | Step | Description |
|---|---|---|
| 1 | Create `ATTEMPT-03_DESIGN_REVIEW.md` | This document |
| 2 | Review it | Confirm the design direction |
| 3 | Measure actual capacity | 4 independent calculations |
| 4 | Measure `schema_valid` rate per model | On a small probe — not part of ATTEMPT-03 |
| 5 | Document the results | In this review or a follow-up |

### 11.2 Requires separate authorization

| # | Step | Authorization needed |
|---|---|---|
| 6 | Protocol amendment | Separate authorization |
| 7 | Stratified design execution | Separate authorization |
| 8 | ATTEMPT-03 execution | Separate authorization |
| 9 | Deviation analysis | Separate authorization |

### 11.3 What we do NOT do yet

- Do not modify the protocol.
- Do not authorize ATTEMPT-03.
- Do not start any API calls.
- Do not assume any `schema_valid` rate.
- Do not merge provider results.

---

## 12. Conclusion

**ATTEMPT-03 — Feasibility and Replication Design** is the recommended direction.

**Zero-cost is possible** — under a stratified design that keeps strata separate, does not merge results, and does not assume a fixed `schema_valid` rate.

**Free limits do not make this impossible** — they limit the design.

**The next step is this review** — not protocol amendment.

**ATTEMPT-03 is not authorized** — and this review does not authorize it.

---

**Document status:** DESIGN REVIEW — not authorized for execution
**Next review:** after capacity measurement
**Author:** Samir Baladi
**Date:** 2026-12-22
**Version:** 0.0.1-dev
