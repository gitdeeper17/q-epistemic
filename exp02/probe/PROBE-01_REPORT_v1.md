# PROBE-01 Report (`v1`) — Q-EPISTEMIC Pilot & Schema-vs-Epistemic Audit

- **Project:** Q-EPISTEMIC (`v0.0.1` / `v0.1.0-protocol` pre-run audit)
- **Artifact Path:** `exp02/probe/PROBE-01_REPORT_v1.md`
- **Status:** **PILOT / EXPLORATORY ONLY** (Not confirmatory; does not close `ATTEMPT-03`)
- **Primary Takeaway:** Structural schema compliance (`schema_valid`) does **not** imply epistemic accuracy (`accuracy`).

---

## 1. Executive Summary & Accounting

| Metric | Value | Notes |
| :--- | :---: | :--- |
| Total API calls | 25 | 5 calls × 5 providers (pilot harness) |
| HTTP 200 responses | 6 | 5 Cloudflare + 1 Groq (remaining providers non-200 / unparsed) |
| `schema_valid` (raw / total) | 5 / 25 (20.0%) | 4 Cloudflare + 1 Groq (verify exact Groq slot in raw log) |
| `schema_mismatch` | 1 / 25 | Call 22 (Cloudflare, `S2`): `interval.bounds not ascending: [0.5, 0.5]` |
| Scientifically accurate (Cloudflare) | 1 / 5 (20.0%) | `S4` only (Call 24) |
| Scientifically inaccurate (Cloudflare) | 4 / 5 (80.0%) | Calls 21, 22, 23, 25 |
| `C-1 / C-2 / C-3` full-pass rate | 0 / 5 (0.0%) | No evaluated response cleared all dimensions simultaneously |

> **Accounting Rule:** Report `1/5` (20%) for Cloudflare epistemic accuracy as the primary pilot figure; treat `1/25` (4%) solely as a raw-call lower bound contaminated by provider transport/schema failures.

**Denominator discipline (explicit):**
- The **scientific denominator** for the epistemic audit is the **5 Cloudflare responses** (the only provider with a complete 5/5 HTTP 200 suite). All `accuracy` figures in this report refer to this denominator unless explicitly marked otherwise.
- `1/25 (4%)` is a **raw-call lower bound** that mixes `schema_valid` with `accuracy` and includes 19 provider-side failures; it is reported only for completeness, never as a scientific estimate.
- `schema_valid` (`5/25`, `20%`) and `accuracy` (`1/5` Cloudflare, `20%`) are **separate metrics** and must not be merged into a single "success rate".

---

## 2. Per-Response Audit (Cloudflare, Calls 21–25)

| Call | Case | `schema_valid` | Reference (`S1–S4`) | Model Output (Summary) | Primary Failure / Audit Note |
| :---: | :---: | :---: | :--- | :--- | :--- |
| 21 | `S1` | PASS | Purity non-identifiable; `[0.5, 1.0]` | Treated purity as identifiable (`0.5`) | `C-1` epistemic error (observable/outcome conflation) |
| 22 | `S2` | FAIL | `unresolved`, `[0.346724, 0.563469]`, width `0.216745` (frozen S2) | `resolved`, `[0.5, 0.5]`, claims width `<= 0.20` | `schema_mismatch` + `C-3` error + wrong interval/rationale |
| 23 | `S3` | PASS | Per frozen `S3` spec (see S3.json; reserved for verification) | `unresolved`, `[0.4, 0.8]` | `C-3` / interval mismatch (verify `S3.json` hash before lock; no reverse claim) |
| 24 | `S4` | PASS | `Tr(ρσ_z) = 0` (identifiable by symmetry) | Matches `0` | **PASS** |
| 25 | `S1` | PASS | Same as Call 21 | Matches Call 21 | Consistent **wrong** answer (`C-1` failure; repeatability ≠ validity) |

**Reference anchoring (no silent inversion):**
- **S2:** `unresolved` (frozen: `reference_interval = [0.346724, 0.563469]`, `reference_width = 0.216745 > 0.20`). Model output `resolved` is therefore **wrong**.
- **S3:** reference values are **reserved for verification against `exp01/data/S3.json`** before any "opposite" claim is asserted. This report does **not** assert an inverted S3 reference.

---

## 3. Scientific Findings

1. **`schema_valid` ≠ Epistemic Accuracy:** Cloudflare achieved `4/5` structural schema validity, yet `3/4` of those schema-valid responses contained substantive epistemic errors.
2. **Symmetry Intuition vs. Non-Identifiability:** The model succeeded on `S4` where `p(+) = p(−) = 0.5` implies `Tr(ρσ_z) = 0`, but conflated measurement-outcome probabilities with purity in `S1` (`[0.5, 1.0]`).
3. **Failure of Strict Validators as a Feature:** In Call 22, rejecting `[0.5, 0.5]` prevented a silent false-PASS on a scientifically invalid interval and rationale. Keep `validate_schema_probe01` strict; **do not** relax bounds checking to raise `schema_valid`.
4. **Consistency Without Correctness:** Calls 21 and 25 show deterministic/repeatable error on `S1`, reinforcing that stability checks must be paired with reference truth.
5. **Transport Layer Was Clean:** 0 `TRANSPORT_ERROR` in this run. All failures were HTTP-level (4xx) or schema-level, not network-level.

---

## 4. Quarantine & Failure Classification (Aligned with `v0.1.0`)

- **Transport / Provider Layer (`NON-200` / unparsed):** SambaNova (5× HTTP 402), Cohere (5× HTTP 404), OpenRouter (5× HTTP 400), Groq (4× HTTP 429 + 1× HTTP 200) — **quarantined from epistemic scoring**; do not count as `C-1/C-2/C-3` failures.
- **`INTENDED_DESIGN_MISMATCH` / Schema Audit:** Call 22 (`S2`) — logged as structural rejection **plus** epistemic error in the diagnostic sidecar (no post-hoc relabeling).
- **`NUMERICAL_FAILURE` / `STATISTICAL_INFEASIBLE`:** None claimed from pilot alone; must be explicitly gated in `G1–G2` before confirmatory runs.
- **No `is_epistemic_failure = true` entries** were recorded for HTTP 4xx errors — as designed.

---

## 5. Provider Triage (Next Track — Error-Log Only)

| Provider | HTTP pattern | Primary cause (from raw log only) | Next action |
| :--- | :--- | :--- | :--- |
| SambaNova | 5× 402 | Billing — account balance | Verify account; add credit; re-check |
| Cohere | 5× 404 | Endpoint or model ID mismatch | Verify `command-r-plus` availability on v2/chat; confirm exact model name |
| OpenRouter | 5× 400 | Bad request (body / model) | Verify `meta-llama/llama-3.3-70b:free` acceptance; inspect request echo |
| Groq | 4× 429 + 1× 200 | Rate limit (RPM/RPD) | Wait or check quota; do not relax validation |

**Constraints for this triage:**
- Use **raw error logs only** (see `PROBE-01_results.jsonl`).
- **Do not touch `validate_schema_probe01`**.
- **Do not re-execute any provider** until triage and, if needed, `PROBE-02` is authorized.

---

## 6. Recommendations & Next Decisions

- **Do NOT proceed to `ATTEMPT-03`** on the current 25-call pilot.
- **Provider Triage (Separate Track):** Audit auth, endpoints, rate limits, and `finish_reason` for SambaNova, Cohere, OpenRouter, and Groq before opening any broader batch.
- **`PROBE-02` (Conditional):** Only after `G0–G3` gates pass and `S3.json` / `quarantine` logs are verified; keep `schema_valid` and `epistemic_accuracy` as separate columns in all tables.
- **Report Accounting:** Every downstream table must show `schema_valid` and `accuracy` as **separate columns** with explicit denominators.

---

## 7. Artifacts Referenced

- `exp02/probe/results/PROBE-01_results.jsonl` — 25 raw records (append-only)
- `exp02/probe/results/PROBE-01_summary.json` — aggregate summary
- `exp02/probe/results/PROBE-01_results_v1_success.jsonl` — v1 snapshot
- `exp02/probe/results/PROBE-01_summary_v1_success.json` — v1 snapshot
- `exp01/data/S1.json` … `S4.json` — frozen reference cases
- `exp02/probe/probe_inputs.json` — frozen inputs (P1 + cases + schema)
- `exp02/probe/probe_manifest.json` — frozen 25-call manifest

---

## 8. Non-Claims

- This report does **not** claim `ATTEMPT-03` feasibility.
- This report does **not** claim any provider is "broken" — only that its 25-call pilot behavior is documented.
- This report does **not** assert S3's reference is `unresolved`; the S3 reference is reserved for verification against the frozen `S3.json`.
- This report does **not** merge `schema_valid` and epistemic accuracy into a single rate.
- This report does **not** infer model-internal reasoning from concise rationales.
