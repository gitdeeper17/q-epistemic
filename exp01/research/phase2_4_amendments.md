# Phase 2.4 — Protocol Amendments

**Date:** 2026-12-21
**Status:** Pending Lock

---

## 1. Model Set Amendment (Section 4)

### Original (Phase 2.3) — 6 models

| Slot | Family | Model ID | Provider |
|:-:|---|---|---|
| 0 | GPT | gpt-6.3-astra | OpenAI |
| 1 | Claude | claude-opus-5-5 | Anthropic |
| 2 | Gemini | gemini-4-hydrogen | Google |
| 3 | Llama | meta-llama/Llama-4-Scout-17B-16E-Instruct | HF gated |
| 4 | Qwen | qwen4-max | Alibaba |
| 5 | Mistral | mistral-large-4-0 | Mistral |

### Verified (Phase 2.4) — 5 active models

| Slot | Family | Model ID | Provider | Status |
|:-:|---|---|---|:-:|
| 0 | GPT | gpt-6.3-astra | OpenAI | ✅ Available |
| 1 | Claude | claude-opus-5-5 | Anthropic | ✅ Available |
| 2 | Gemini | gemini-4-hydrogen | Google | ✅ Available |
| 3 | Llama | — | — | ❌ Excluded |
| 4 | Qwen | qwen/qwen3.8-27b | Groq | ✅ Replaced |
| 5 | Mistral | mistral-medium-3-5 | Mistral | ✅ Replaced |

### Amendment summary

- **Slot 3 — Excluded.** Llama 4 Scout gated (HTTP 403 on file access after metadata 200). Manual license approval + local hardware not verified. Excluded.
- **Slot 4 — Replaced.** Qwen4-Max requires Alibaba Cloud (not used). Replaced with `qwen/qwen3.8-27b` via Groq. **Not the same model.**
- **Slot 5 — Replaced.** `mistral-large-4-0` not in Mistral API catalog (51 models). Replaced with `mistral-medium-3-5`. **Different model class (Large → Medium).**

### Final model IDs

| Slot | Exact model ID | Provider | Verified |
|:-:|---|---|:-:|
| 0 | `gpt-6.3-astra` | OpenAI | 2026-12-21 |
| 1 | `claude-opus-5-5` | Anthropic | 2026-12-21 |
| 2 | `gemini-4-hydrogen` | Google | 2026-12-21 |
| 4 | `qwen/qwen3.8-27b` | Groq | 2026-12-21 |
| 5 | `mistral-medium-3-5` | Mistral | 2026-12-21 |

---

## 2. Execution Order Amendment (Section 16)

### Permutation — unchanged

Seed `20261223` + `PCG64` + `permutation(144)` — **unchanged**.

Slot 3 remains reserved. All 24 slots (4 cases × 2 prompts × 3 repeats) marked `EXCLUDED`.

### Counts

- Total slots in permutation: **144**
- Active: **120** (5 families × 4 × 2 × 3)
- Excluded: **24** (slot 3 × 4 × 2 × 3)

### Frozen artifact

`exp01/config/execution_order.json` — **SHA-256:** `090512d7ba6aa4627e367b211fb22f036018e286bb48fef4442ba31f6e4919a6`

---

## 3. Provider requirements

- OpenAI API key — slot 0
- Anthropic API key — slot 1
- Google API key — slot 2
- Groq API key — slot 4
- Mistral API key — slot 5

**All five keys — available.**

---

## 4. Discrepancy with Phase 2.3

Phase 2.3 — 6 models. Phase 2.4 — 5 active models (3 unchanged + 2 replaced + 1 excluded).

**This amendment must be reflected in the locked protocol.**

The Phase 2.3 text remains unchanged in the archive. The amendment is recorded separately and referenced by the locked protocol.

---

**Status:** Pending protocol lock.

**No model has been called. No data has been generated for execution.**
