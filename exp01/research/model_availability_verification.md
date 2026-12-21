# Model Availability Verification — Results

**Date:** 2026-12-21
**Scope:** Read-only model-list / model-detail endpoints only. No inference.

---

## Slot 0 — GPT-6.3 Astra

**Provider:** OpenAI
**Endpoint:** `GET https://api.openai.com/v1/models`
**Result:** `Total: 95 models`
**`gpt-6.3-astra` in list:** `True`
**Status:** ✅ **AVAILABLE**

---

## Slot 1 — Claude Opus 5.5

**Provider:** Anthropic
**Endpoint:** `GET https://api.anthropic.com/v1/models`
**Result:** `Total: 13 models`
**`claude-opus-5-5` in list:** `True`
**Status:** ✅ **AVAILABLE**

---

## Slot 2 — Gemini 4 Hydrogen

**Provider:** Google
**Endpoint:** `GET https://generativelanguage.googleapis.com/v1/models`
**Result:** `Total: 34 models`
**`models/gemini-4-hydrogen` in list:** `True`
**Status:** ✅ **AVAILABLE**

---

## Slot 3 — Llama 4 Scout Instruct

**Provider:** Meta via HF gated repository
**Endpoint:** `GET https://huggingface.co/api/models/meta-llama/Llama-4-Scout-17B-16E-Instruct`
**Result:** HTTP 200 (metadata)
**File access test:** `GET /resolve/main/config.json` → HTTP 403
**Cause:** `gated: manual` — license agreement required. Manual approval needed.
**Hardware requirements:** ~109B params, ~217 GB safetensors
**Status:** ❌ **EXCLUDED** (2026-12-21 decision)

---

## Slot 4 — Qwen4-Max (original) / Qwen3.8-27B (replacement)

**Original Provider:** Alibaba Cloud Model Studio
**Original:** `qwen4-max` — Alibaba Cloud account required (declined)

**Replacement Provider:** Groq
**Replacement model:** `qwen/qwen3.8-27b`
**Endpoint:** `GET https://api.groq.com/openai/v1/models`
**Result:** `Total: 11 models`
**`qwen/qwen3.8-27b` in list:** `True`
**Status:** ✅ **REPLACED — AVAILABLE via Groq**

---

## Slot 5 — Mistral Large 4 (original) / Mistral Medium 3.5 (replacement)

**Original Provider:** Mistral AI
**Original model:** `mistral-large-4-0`
**Result:** `Total: 51 models`
**`mistral-large-4-0` in list:** `False` (no `large` models present)
**Cause:** Not in current Mistral API catalog

**Replacement:** `mistral-medium-3-5`
**`mistral-medium-3-5` in list:** `True`
**Status:** ✅ **REPLACED — AVAILABLE**

---

## Summary

| Slot | Original | Verified | Status | Provider |
|:-:|---|---|:-:|---|
| 0 | `gpt-6.3-astra` | `gpt-6.3-astra` | ✅ Available | OpenAI |
| 1 | `claude-opus-5-5` | `claude-opus-5-5` | ✅ Available | Anthropic |
| 2 | `gemini-4-hydrogen` | `gemini-4-hydrogen` | ✅ Available | Google |
| 3 | `Llama-4-Scout-17B-16E` | — | ❌ Excluded | — |
| 4 | `qwen4-max` | `qwen/qwen3.8-27b` | ✅ Replaced | Groq |
| 5 | `mistral-large-4-0` | `mistral-medium-3-5` | ✅ Replaced | Mistral |

**5 active models — all available.**

---

**No inference calls were made during this verification.**
**No model weights were downloaded.**
**No data was generated.**
