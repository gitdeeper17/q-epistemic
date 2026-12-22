# PROBE-02 Report (`v1`) — Complementary Probe

- **Project:** Q-EPISTEMIC (`v0.0.1` / `v0.1.0-protocol` pre-run audit)
- **Artifact Path:** `exp02/probe/PROBE-02_REPORT_v1.md`
- **Status:** **PILOT / EXPLORATORY ONLY** — does not close `ATTEMPT-03`
- **Parent probe:** PROBE-01 (results preserved untouched)
- **Companion documents:**
  - `PROBE-02_FAILURE_TAXONOMY_v1.md` — layered failure classification
  - `PROBE-01_REPORT_v1.md` — epistemic audit (parent)
  - `PROBE-01_PROVIDER_TRIAGE_v1.md` — provider triage (parent)

---

## 1. Executive Summary

PROBE-02 is a **complementary probe** — not a re-run of PROBE-01.
It tests two providers under controlled conditions:

| Provider | Calls | HTTP 200 | Schema valid |
|---|---:|---:|---:|
| **Cloudflare** | 5 | 5/5 | 4/5 |
| **Groq** (throttled 12s) | 5 | 2/5 | 1/5 |
| **Total** | 10 | 7/10 | 5/10 |

**Per-provider denominators apply.** The aggregate 5/10 is reported for completeness, not as a scientific estimate.

**Three key findings:**
1. **Cloudflare is consistent with PROBE-01** (4/5 schema_valid, 1 schema_mismatch on S2).
2. **Groq throttle 12s is insufficient** — 3 × 429 after call 7.
3. **New failure mode: `TRUNCATION_CUTOFF`** — Groq call 7 produced 2000 reasoning tokens and 0 content tokens, hitting the `max_completion_tokens` budget before producing JSON. This is **not** malformed JSON.

---

## 2. Design (Frozen)

| Field | Value |
|---|---|
| Probe ID | PROBE-02 |
| Manifest | `probe_manifest_02.json` |
| Authorization | `PROBE-02_AUTHORIZATION.md` (owner-signed) |
| Providers | Cloudflare (5), Groq (5, 12s throttle) |
| Manifest hash | `7a8b3fdf7435a56467568500d8aae45c8e3602e03c4c9d2877de1d388fe3a2c5` |
| Protocol | Locked (`phase2_4_draft.md`, unchanged) |
| Schema validator | `validate_schema_probe01` (unchanged) |
| Prompt | P1 (unchanged) |
| Cases | S1–S4 (unchanged) |
| Amendments | None |

---

## 3. Results — Full Table (10 calls, 4-layer classification)

| Call | Provider | Case | L1 Transport | L2 Generation | L3 Schema | L4 Semantic |
|---:|---|---|---|---|---|---|
| 1 | Cloudflare | S1 | 200 | COMPLETE | SCHEMA_VALID | not evaluated |
| 2 | Cloudflare | S2 | 200 | COMPLETE | SCHEMA_MISMATCH | not evaluated |
| 3 | Cloudflare | S3 | 200 | COMPLETE | SCHEMA_VALID | not evaluated |
| 4 | Cloudflare | S4 | 200 | COMPLETE | SCHEMA_VALID | not evaluated |
| 5 | Cloudflare | S1 (r) | 200 | COMPLETE | SCHEMA_VALID | not evaluated |
| 6 | Groq | S1 | 200 | COMPLETE | SCHEMA_VALID | not evaluated |
| **7** | **Groq** | **S2** | **200** | **TRUNCATION_CUTOFF** | **NOT_EVALUATED** | **not evaluated** |
| 8 | Groq | S3 | 429 | — | — | — |
| 9 | Groq | S4 | 429 | — | — | — |
| 10 | Groq | S1 (r) | 429 | — | — | — |

**Layer 1 (Transport):** 7/10 HTTP 200 (Cloudflare 5/5, Groq 2/5). 3 × 429 (Groq).
**Layer 2 (Generation):** 6 COMPLETE, 1 TRUNCATION_CUTOFF, 3 not reached (429).
**Layer 3 (Schema):** Cloudflare 4/5, Groq 1/5.
**Layer 4 (Semantic):** Not evaluated (out of scope for PROBE-02).

---

## 4. Per-Provider Analysis

### 4.1 Cloudflare — Consistent with PROBE-01

| Case | PROBE-01 | PROBE-02 | Match |
|---|---|---|---|
| S1 | SCHEMA_VALID | SCHEMA_VALID | ✅ |
| S2 | SCHEMA_MISMATCH | SCHEMA_MISMATCH | ✅ |
| S3 | SCHEMA_VALID | SCHEMA_VALID | ✅ |
| S4 | SCHEMA_VALID | SCHEMA_VALID | ✅ |
| S1 repeat | SCHEMA_VALID | SCHEMA_VALID | ✅ |

**Conclusion:** Cloudflare's behavior is **deterministic** across PROBE-01 and PROBE-02 for all five slots. The S2 schema_mismatch (`interval.bounds not ascending: [0.5, 0.5]`) reproduces exactly.

### 4.2 Groq — Three Distinct Behaviors

| Case | PROBE-01 | PROBE-02 | Notes |
|---|---|---|---|
| S1 | SCHEMA_VALID (1/5) | SCHEMA_VALID | Reproducible success |
| S2 | 429 | **TRUNCATION_CUTOFF** | New failure mode (call 7) |
| S3 | 429 | 429 | Rate limit persists |
| S4 | 429 | 429 | Rate limit persists |
| S1 repeat | 429 | 429 | Rate limit persists |

**Observations:**
1. **Call 6 (S1)** succeeded despite throttle — 1 of 5.
2. **Call 7 (S2)** succeeded at HTTP level but produced **zero content** — 2000 reasoning tokens consumed the entire `max_completion_tokens=2000` budget.
3. **Calls 8-10 (S3/S4/S1r)** hit 429 — 12s throttle insufficient after call 7's heavy token use.

---

## 5. Comparison: PROBE-01 vs PROBE-02

### 5.1 Cloudflare — Reproducible

- **PROBE-01**: 5/5 HTTP 200, 4/5 schema_valid, 1 schema_mismatch (S2).
- **PROBE-02**: 5/5 HTTP 200, 4/5 schema_valid, 1 schema_mismatch (S2).
- **Determinism**: ✅ Confirmed for 5/5 slots.

### 5.2 Groq — New Behavior Observed

- **PROBE-01**: 1/5 HTTP 200 (S1), 4/5 429. No `PARSE_ERROR`.
- **PROBE-02**: 2/5 HTTP 200 (S1, S2), 3/5 429. **1 PARSE_ERROR (S2 — TRUNCATION_CUTOFF)**.
- **New failure mode**: `TRUNCATION_CUTOFF` — **not observed in PROBE-01**.

### 5.3 New Scientific Insight

**`schema_valid ≠ semantic accuracy`** (PROBE-01) — and now also:

**`HTTP 200 ≠ generation complete ≠ schema valid ≠ semantic correct`**

Four layers must be reported separately.

---

## 6. Failure Taxonomy v1 (Summary)

See `PROBE-02_FAILURE_TAXONOMY_v1.md` for full text.

**Four layers:**
- **L1 Transport** — HTTP status, network, auth, rate limit
- **L2 Generation** — `finish_reason` (stop/length/...), `content` empty vs present
- **L3 Schema** — JSON parse + `validate_schema_probe01`
- **L4 Semantic** — epistemic correctness vs S1–S4 reference

**New failure class:** `TRUNCATION_CUTOFF` (L2) — distinct from `MALFORMED_JSON` (L3).

**Reasoning Budget Exhaustion** — proposed label for the Groq call 7 pattern:
- `finish_reason: length`
- `content: ""`
- `reasoning_tokens: 2000`
- `completion_tokens: 2000`

The model did not produce malformed JSON — it **never reached the JSON stage**.

---

## 7. Recommendations

### 7.1 For the Paper

- Report **four layers separately** — not a single success rate.
- **Do not** classify Groq call 7 as "malformed JSON".
- **Use** `TRUNCATION_CUTOFF` as a distinct failure class.
- **Do not** infer epistemic correctness from `schema_valid`.
- **Do not** infer comprehension from reasoning length.

### 7.2 For Follow-up Probes

| Probe | Change | Status |
|---|---|---|
| PROBE-03a | `max_completion_tokens: 4000` (Groq only) | Proposed, not authorized |
| PROBE-03b | `reasoning_effort: low` (if supported) | Proposed, not authorized |

Neither is authorized. Each requires its own manifest and signed authorization.

### 7.3 For ATTEMPT-03

- **Not authorized.**
- **Do not proceed** based on PROBE-01 + PROBE-02 alone.
- Cloudflare is the only provider with 5/5 HTTP 200 and 4/5 schema_valid across two probes.
- Groq needs either larger token budget or lower reasoning effort to be viable.
- Cohere, OpenRouter, SambaNova remain excluded (see `PROBE-01_PROVIDER_TRIAGE_v1.md`).

---

## 8. Non-Claims

- Does **not** claim any provider is usable/unusable.
- Does **not** claim epistemic correctness of any response.
- Does **not** merge the four layers.
- Does **not** reclassify PROBE-01 results.
- Does **not** authorize PROBE-03a / PROBE-03b / ATTEMPT-03.
- Does **not** infer comprehension from reasoning length.

---

## 9. Artifacts

- `exp02/probe/probe_manifest_02.json` — frozen 10-call manifest
- `exp02/probe/PROBE-02_AUTHORIZATION.md` — signed authorization
- `exp02/probe/results/PROBE-02_results.jsonl` — raw results (10 calls)
- `exp02/probe/results/PROBE-02_summary.json` — summary
- `exp02/probe/PROBE-02_FAILURE_TAXONOMY_v1.md` — failure taxonomy
- `exp02/probe/PROBE-01_REPORT_v1.md` — parent epistemic audit
- `exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md` — parent provider triage
- `exp02/probe/PROBE-02_REPORT_v1.md` — **this file**
