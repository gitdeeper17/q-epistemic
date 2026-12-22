# Amendment 001 — Validation Report

**Project:** Q-EPISTEMIC
**Version:** v0.2.0-dev
**Date:** 2026-12-22
**Status:** PENDING — 6 conditions
**Amendment:** 001

---

## 1. Validation gate — 6 conditions

| # | Condition | Status |
|---:|---|---|
| 1 | Changes reviewed | PENDING |
| 2 | Call distribution consistency verified | PENDING |
| 3 | Free tier limits verified | PENDING |
| 4 | Model IDs verified | PENDING |
| 5 | New SHA-256 computed | PENDING |
| 6 | Deviations from original protocol documented | PENDING |

---

## 2. Condition 1 — Changes reviewed

The following files are part of Amendment 001:

- `exp01/research/amendment_001_attempt_03.md`
- `exp01/research/protocol_v0.2.0.md`
- `exp01/research/stratified_design.md`
- `exp01/config/provider_model_mapping.json`
- `exp01/research/amendment_validation_report.md`
- `SHA256SUMS`

**Status:** PENDING — review by author.

---

## 3. Condition 2 — Call distribution consistency

| Stratum | Model | Calls (daily) | Status |
|---|---|---:|---|
| A | Groq `qwen/qwen3.8-27b` | 100 | Verified (official docs) |
| B | SambaNova `gpt-oss-120b` | 12,000 | **Not verified** |
| B | Cohere `command-r-plus` | 33 | Verified (official docs) |
| B | OpenRouter `:free` | 50 | Verified (official docs) |
| C | Cloudflare `llama-3.3-70b` | ~10 | Verified (official docs) |

**Status:** PENDING — SambaNova capacity not verified by probe.

---

## 4. Condition 3 — Free tier limits verified

| Provider | Free tier verified | Source |
|---|---|---|
| Groq | Yes | Official docs |
| SambaNova | Yes | Official docs |
| Cohere | Yes | Official docs |
| OpenRouter | Yes | Official docs |
| Cloudflare | Yes | Official docs |
| Google | Yes | Official docs |

**Status:** PENDING — verification from official docs only, not by probe.

---

## 5. Condition 4 — Model IDs verified

| Model ID | Verified | Source |
|---|---|---|
| `qwen/qwen3.8-27b` (Groq) | Yes | Official docs |
| `gpt-oss-120b` (SambaNova) | Yes | Official docs |
| `command-r-plus` (Cohere) | Yes | Official docs |
| `meta-llama/llama-3.3-70b:free` (OpenRouter) | Yes | Official docs |
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` (Cloudflare) | Yes | Official docs |

**Status:** PENDING — verification from official docs only, not by probe.

---

## 6. Condition 5 — New SHA-256

- Computed: PENDING
- `SHA256SUMS` file: PENDING

---

## 7. Condition 6 — Deviations documented

| Deviation | Documented |
|---|---|
| Original protocol preserved | Yes |
| Providers changed | Yes — `amendment_001_attempt_03.md` |
| Models changed | Yes — `provider_model_mapping.json` |
| Slots changed | Yes — TBD |
| Analysis changed | Yes — stratified |
| Schema_valid assumption | Yes — not assumed |
| Independence unit | Yes — slot |
| Cost | Yes — zero |

**Status:** PENDING — final review.

---

## 8. Overall status

**PENDING — 6 conditions**

**The amended protocol is not ready for execution until all 6 conditions are met.**

---

## 9. Next steps

| # | Step | Authorization |
|---:|---|---|
| 1 | Review changes | Author |
| 2 | Verify call distribution | Author |
| 3 | Verify free tier limits | Author |
| 4 | Verify model IDs | Author |
| 5 | Compute SHA-256 | Author |
| 6 | Document deviations | Author |
| 7 | Probe | ❌ NOT AUTHORIZED |
| 8 | ATTEMPT-03 | ❌ NOT AUTHORIZED |

---

## 10. References

- `exp01/research/amendment_001_attempt_03.md`
- `exp01/research/protocol_v0.2.0.md`
- `exp01/research/stratified_design.md`
- `exp01/config/provider_model_mapping.json`
- `SHA256SUMS`

---

**Validation report — PENDING**
