# ATTEMPT-03 — Stratified Design

**Project:** Q-EPISTEMIC
**Version:** v0.2.0-dev
**Date:** 2026-12-22
**Status:** DESIGN — PENDING VALIDATION — NOT EXECUTABLE

---

## 1. Purpose

This document specifies the stratified design for ATTEMPT-03. It keeps providers and models separate, prevents provider dominance, and does not assume schema_valid rates.

---

## 2. Strata

| Stratum | Content | Examples |
|---|---|---|
| A | Original models, if available free | `qwen/qwen3.8-27b` via Groq |
| B | Free alternative models | SambaNova `gpt-oss-120b`, Cohere `command-r-plus`, OpenRouter `:free` |
| C | Different execution interface | Cloudflare Workers AI |

---

## 3. Stratum rules

| Rule | Description |
|---|---|
| Identity | Each stratum retains its identity and source |
| No merge | Results are not merged automatically |
| Separate analysis | Each stratum analyzed separately |
| Separate reporting | Each stratum reported separately |
| No cross-stratum comparison | Comparisons across strata are not automatic |

---

## 4. Independence unit

**Unit:** slot (model × case × prompt × repeat).

**Four distinct numbers:**
- API calls.
- Valid responses.
- Independent units.
- Comparisons.

These are not the same number.

---

## 5. Schema validity

- Not assumed.
- Measured per model, per provider, per stratum.
- p̂ = 3.33% (4/120) is a **previous observation**, not a **fixed rate**.
- No distribution across the 5 models.

---

## 6. Capacity calculation

- See `ATTEMPT-03_CAPACITY_ASSESSMENT.md`.
- No 12,000 call assumption.
- SambaNova capacity: **NOT verified** by probe.
- Total capacity: **~12,193 call/day** (theoretical).

---

## 7. What this design does NOT do

- It does not merge results across strata.
- It does not assume a fixed schema_valid rate.
- It does not authorize API calls.
- It does not authorize ATTEMPT-03.
- It does not treat n=400 as a guarantee.

---

## 8. Validation gate

See `amendment_validation_report.md` — 6 conditions.

---

## 9. References

- `exp01/research/amendment_001_attempt_03.md` — amendment 001
- `exp01/research/protocol_v0.2.0.md` — amended protocol
- `exp01/config/provider_model_mapping.json` — provider → model mapping
- `exp01/research/amendment_validation_report.md` — validation report
- `ATTEMPT-03_CAPACITY_ASSESSMENT.md` — capacity assessment
- `SHA256SUMS` — file hashes

---

**Stratified design — PENDING VALIDATION**
