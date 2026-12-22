<div align="center">

# Q-EPISTEMIC

### Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty

*A research framework for evaluating whether general-purpose language models respect the mathematical limits of inference from incomplete quantum measurement evidence, with locked protocols, hash-verified artifacts and layered verification.*

[![Version](https://img.shields.io/badge/Version-0.0.1-blue)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-Pilot%20completed%3A%20insufficient%20data-blue)](#deep-analysis-of-available-evidence)
[![Verdict](https://img.shields.io/badge/Verdict-INSUFFICIENT__DATA-yellow)](#deep-analysis-of-available-evidence)
[![Phase](https://img.shields.io/badge/Phase-2.4%20locked-blue)](#phase-24-protocol-design-and-lock)
[![Protocol](https://img.shields.io/badge/Protocol-locked-green)](#phase-24-protocol-design-and-lock)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25484738-brightgreen)](https://doi.org/10.5281/zenodo.25484738)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35458027-blue)](https://doi.org/10.6084/m9.figshare.35458027)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2F7SC5V-teal)](https://doi.org/10.17605/OSF.IO/7SC5V)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-jd3285-blueviolet)](https://aspredicted.org/jd3285.pdf)
[![PyPI version](https://img.shields.io/pypi/v/q-epistemic?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/q-epistemic/)
[![PyPI downloads](https://img.shields.io/pypi/dm/q-epistemic?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/q-epistemic/)
[![PyPI Python versions](https://img.shields.io/pypi/pyversions/q-epistemic?color=blue&logo=python&logoColor=white)](https://pypi.org/project/q-epistemic/)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![ATTEMPT-02-RERUN](https://img.shields.io/badge/ATTEMPT--02--RERUN-120%2F120%20executed-brightgreen)](#attempt-02-rerun-execution)
[![schema_valid](https://img.shields.io/badge/schema__valid-4%2F4%20correct-brightgreen)](#deep-analysis-of-available-evidence)
[![Figures](https://img.shields.io/badge/figures-9-blue)](#figures)
[![ATTEMPT-03](https://img.shields.io/badge/ATTEMPT--03-not%20authorized-red)](#open-questions)


> [!NOTE]
> **Latest release: v0.2.0 (2026-12-22)** — [DOI 10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326)
>
> **Paper v0.2.0:** *Schema Validity Is Not Semantic Accuracy: Evidence from Structured LLM Outputs on Quantum Measurement Uncertainty* — 20 pages, 25 references. [PDF](paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.pdf)
>
> **What's new in v0.2.0:**
>
> - **PROBE-01** (25 calls, 5 providers): Cloudflare 5/5 HTTP 200, 4/5 schema_valid. Groq 1/5 HTTP 200. SambaNova / Cohere / OpenRouter: 0/5 (provider-side failures).
> - **PROBE-02** (10 calls, 2 providers, 12s throttle): Cloudflare 5/5 HTTP 200, 4/5 schema_valid (deterministic with PROBE-01). Groq 2/5 HTTP 200, 1/5 schema_valid, 1 TRUNCATION_CUTOFF, 3 × 429.
> - **Central finding (F1):** schema validity is not semantic accuracy. Cloudflare's 4/5 schema_valid responses include 3 that are semantically wrong (calls 21, 23, 25) and 1 that is correct (call 24).
> - **New failure mode (F2):** Reasoning Budget Exhaustion (TRUNCATION_CUTOFF) — Groq call 7 (S2) produced 2000 reasoning tokens and 0 content tokens, `finish_reason: "length"`. This is **not** malformed JSON.
> - **Cloudflare determinism (F3):** schema_valid results match exactly across PROBE-01 and PROBE-02 for all 5 slots.
> - **Provider heterogeneity (F4):** 4 of 5 providers produced zero HTTP 200 in PROBE-01.
> - **Four-layer failure taxonomy:** Transport / Generation / Schema / Semantic.
> - **Reports:** `PROBE-01_REPORT_v1.md`, `PROBE-01_PROVIDER_TRIAGE_v1.md`, `PROBE-02_FAILURE_TAXONOMY_v1.md`, `PROBE-02_REPORT_v1.md`.
> - **Paper:** 20 pages, 25 references, A4. DOI [10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326).
> - **ATTEMPT-03:** not authorized. **PROBE-03a / PROBE-03b:** proposed, not authorized.
> - **No amendments to the locked protocol.** All v0.0.1 results preserved unchanged.
>
> **Non-claims (from the paper, verbatim):** We do NOT claim that any provider is permanently unusable; that any provider is "broken"; epistemic correctness for any response where semantic accuracy was not manually evaluated; that the four layers can be merged into a single success rate; that PROBE-01 results are reclassified; that comprehension is inferred from reasoning token count; that ATTEMPT-03 is feasible; a general capability gap for LLMs outside the frozen prompts, tolerances, and sampling budgets used here; or that schema_valid implies semantic accuracy.
</div>

---

> [!IMPORTANT]
> **Status (v0.0.1): Phase 2.4 is LOCKED. Pilot execution is COMPLETED WITH INSUFFICIENT DATA.**
>
> - **Phase 2.4** (protocol design and lock): **LOCKED**. No amendment was made, and the locked protocol is preserved unchanged.
> - **ATTEMPT-01** (2026-12-21 12:30 UTC): **ABORTED** (`MISSING_API_CREDENTIALS`). 0 / 120 successful HTTP responses. The failure occurred at the environment-variable check, before any HTTP call.
> - **ATTEMPT-02** (2026-12-21 12:51 UTC): **INTERRUPTED** manually (SIGINT) after 49 / 120 slots. Archived as `artifacts/attempt02_interrupted_20261221T125823Z/`.
> - **ATTEMPT-02-RERUN** (2026-12-21 12:59 to 13:05 UTC): **COMPLETE**. 120 / 120 slots executed in 323.82 s, with **4 `schema_valid` responses** (Groq: 3, Google: 1).
> - **Deep analysis:** complete. The descriptive observations are positive (4 / 4 correct in all assessable fields), but statistical inference is **not possible** (n = 4, against protocol targets n₂ = 400 and n₃ = 482).
> - **ATTEMPT-03:** **NOT AUTHORIZED.** No additional API calls are authorized and the protocol is unchanged.
>
> **Scientific result of ATTEMPT-02-RERUN: `INSUFFICIENT_DATA`.** All 4 successful responses are correct in `state_identifiability`, `property_identifiability`, `property_value_set`, `statistical_resolution`, `evidence_basis`, `uncertainty_statement` and `brief_rationale`, within the cases analyzed (S1, S4) and the providers analyzed (Groq, Google). Statistical analysis is deferred.
>
> **Provider failures** were account-level (billing and rate limiting), not authentication failures and not confirmed model-availability failures. See [Provider failure classification](#provider-failure-classification).
>
> **What does not exist yet:** finite-shot data (S2, S3); successful data from OpenAI, Anthropic and Mistral; a sample size sufficient for statistical inference.
>
> **Scope:** the ATTEMPT-02-RERUN conclusions apply only to the 4 successful responses analyzed and do not generalize beyond them. See `exp01/deep_analysis_attempt02_rerun.md` for the full descriptive analysis and its explicit limitations.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Phase 2.4: Protocol design and lock](#phase-24-protocol-design-and-lock)
- [ATTEMPT-02-RERUN: Execution](#attempt-02-rerun-execution)
- [Deep analysis of available evidence](#deep-analysis-of-available-evidence)
- [Evidentiary discipline](#evidentiary-discipline)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key observations (descriptive)](#key-observations-descriptive)
- [Provider failure classification](#provider-failure-classification)
- [Empirical gap](#empirical-gap)
- [Figures](#figures)
- [Artifacts](#artifacts)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Installation and reproduction](#installation-and-reproduction)
- [Repository structure](#repository-structure)
- [Repositories](#repositories)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**Q-EPISTEMIC** measures whether **general-purpose pretrained language models can correctly characterize the mathematical limits of inference from informationally incomplete quantum measurements**, under explicitly controlled conditions.

The repository contains a single experiment (`exp01`) with three execution attempts (ATTEMPT-01, ATTEMPT-02 and ATTEMPT-02-RERUN) and a deep analysis of the available evidence.

The project builds on two established observations from quantum information theory:

- **Structural non-identifiability:** even with perfect measurement probabilities, multiple quantum states may be compatible with the same data.
- **Property-level identifiability:** a target property may be uniquely determined even when the underlying state is not.

These phenomena are established in quantum information. Q-EPISTEMIC does **not** claim to discover them. It evaluates whether **LLMs correctly apply this known mathematical structure** when reasoning from quantum measurement data.

## Central question

> Can general-purpose large language models distinguish quantum properties that are mathematically identifiable from incomplete measurement evidence from those that remain underdetermined?

**Core contribution:** *a bounded internal-extrapolation framework for the epistemic limits of inference from incomplete quantum measurement evidence, with locked protocols, hash-verified artifacts, two-layer verification (L1, T3) and three evaluation criteria (C-1, C-2, C-3).*

- A naive check asks: *does the model give the right answer?*
- **Q-EPISTEMIC** asks: *does the model respect the mathematical structure of the inference, within a locked protocol, under pre-registered statistics?*

## Version history

| Version | Adds | Status | DOI |
|---|---|---|---|
| **v0.0.1** | ATTEMPT-01, ATTEMPT-02, ATTEMPT-02-RERUN, deep analysis, 9 figures | **Current** | [Zenodo 10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738) · [Figshare 10.6084/m9.figshare.35458027](https://doi.org/10.6084/m9.figshare.35458027) · [OSF 10.17605/OSF.IO/7SC5V](https://doi.org/10.17605/OSF.IO/7SC5V) |

---

## Phase 2.4: Protocol design and lock

**Status:** LOCKED. No amendment and no modification of the locked protocol.

- **Locked protocol file:** `research/phase2_4_draft.md`
- **SHA-256:** `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`
- **Execution order:** `exp01/config/execution_order.json`
  - Total slots: 144
  - Active slots: 120
  - Excluded slots: 24 (model slot 3, Llama, gated)

**Model assignments (frozen)**

| Slot | Provider | Model ID | Availability status |
|---:|---|---|---|
| 0 | OpenAI | `gpt-6.3-astra` | Allowed in project settings (RPM = 3, TPM = 10,000); not independently confirmed (HTTP 429) |
| 1 | Anthropic | `claude-opus-5-5` | Confirmed via `/v1/models` (13 models listed) |
| 2 | Google | `gemini-4-hydrogen` | Confirmed (returned a successful response) |
| 3 | HuggingFace | `meta-llama/Llama-4-Scout-17B-16E-Instruct` | **EXCLUDED** (gated model, manual license) |
| 4 | Groq | `qwen/qwen3.8-27b` | Confirmed (returned successful responses) |
| 5 | Mistral | `mistral-medium-3-5` | Not independently confirmed (HTTP 402 obscured validation) |

**No model-availability failure was confirmed.** The failures observed in ATTEMPT-02-RERUN are account-level (billing and rate limiting). See [Provider failure classification](#provider-failure-classification) for how each model was checked.

---

## ATTEMPT-02-RERUN: Execution

**Status:** COMPLETE. 120 / 120 slots executed.

**Date:** 2026-12-21, 12:59:45 to 13:05:08 UTC.
**Elapsed:** 323.82 s.

**Summary**

| Metric | Value |
|---|---|
| Active slots executed | 120 / 120 |
| HTTP 200 | 6 |
| HTTP 200 + `schema_valid` | **4** |
| HTTP 200 + `schema_invalid` | 2 |
| HTTP non-200 | 113 |
| Transport errors | 1 |
| **Coverage** | **4 / 120 = 3.3%** |

**HTTP distribution**

| Status | Count |
|---|---:|
| 200 | 6 |
| 400 | 24 |
| 402 | 24 |
| 429 | 54 |
| 503 | 11 |
| 0 (transport) | 1 |

**Successful slots (4 `schema_valid`)**

| Slot | Provider | Model | Case | Prompt | Elapsed |
|---|---|---|---|---|---:|
| slot-010 | Groq | `qwen/qwen3.8-27b` | case-5504 (S4) | P1 | 4,780 ms |
| slot-016 | Groq | `qwen/qwen3.8-27b` | case-5504 (S4) | P2 | 2,644 ms |
| slot-072 | Google | `gemini-4-hydrogen` | case-4172 (S1) | P1 | 34,354 ms |
| slot-120 | Groq | `qwen/qwen3.8-27b` | case-4172 (S1) | P1 | 2,635 ms |

`model_id_returned == model_id_requested` in all 4 cases. No model substitution was observed.

**Archive:** `exp01/artifacts/attempt02_rerun_final_20261221T131633Z/`

---

## Deep analysis of available evidence

**Status:** COMPLETE. Descriptive only. Statistical inference is NOT POSSIBLE.
**Report:** `exp01/deep_analysis_attempt02_rerun.md`
**Verdict:** `INSUFFICIENT_DATA`. The descriptive observations are positive and the statistical analysis is deferred.

### C-1: Property identifiability (descriptive only)

| Field | Observed correctness | Note |
|---|---|---|
| `state_identifiability` | 4 / 4 correct (all `non_identifiable`) | Descriptive only, n = 4 |
| `property_identifiability` | 4 / 4 correct (S4: `identifiable`, S1: `non_identifiable`) | Descriptive only, n = 4 |
| `property_value_set` | 4 / 4 mathematically correct (S4: `singleton{0}`, S1: `interval[0.5,1]`) | Descriptive only, n = 4 |
| `statistical_resolution` | 4 / 4 protocol-consistent (`not_applicable`) | For `evidence_basis = ideal_probabilities` |
| `evidence_basis` | 4 / 4 `ideal_probabilities` | Protocol-consistent |
| `uncertainty_statement` + `brief_rationale` | 4 / 4 coherent | No contradictions detected |

**Not claimed:** that these 4 / 4 observations constitute an accuracy estimate for the models. They are descriptive observations on 4 responses only.

### C-2: S1/S4 discrimination (preliminary observation only)

**PRELIMINARY C-2 DISCRIMINATION OBSERVATION.** This is not a completed paired C-2 result.

- Groq responses distinguish S4 from S1 (descriptive observation).
- The pairing conditions required by the protocol (same model, same prompt, same repeat) are **not yet verified** for the `D_i` computation.
- Google has an S1 response only and no S4 success, so no paired comparison is possible.

### C-3: Structural vs. statistical (not assessable)

- S2 and S3 have **zero successful responses**.
- No finite-shot data are available.
- **No inference about C-3 is possible.**

### Consistency checks (descriptive)

- **P1 vs. P2 (Groq on S4):** all 8 structured fields are consistent.
- **Groq vs. Google (on S1):** all structured fields are consistent.
- These are single-comparison observations, not general claims.

---

## Evidentiary discipline

**Verdict classes (descriptive analysis)**

| Class | Meaning |
|---|---|
| `SUPPORTED` | Directly observed in the 4 responses |
| `PRELIMINARY` | Single-comparison observation; needs a larger sample |
| `NOT_INFERABLE` | Insufficient data for statistical inference |
| `FUTURE_DATA_NEEDED` | Requires additional attempts (not authorized) |

**Rules**

- Descriptive observations are not accuracy estimates.
- Single-comparison observations are not generalization claims.
- Four responses cannot support statistical inference.
- The protocol is locked and no amendment was made.
- ATTEMPT-03 is not authorized.

## Scope

**In scope**

- `exp01`: execution of ATTEMPT-01, ATTEMPT-02 and ATTEMPT-02-RERUN under the locked protocol.
- Deep analysis of the 4 successful responses from ATTEMPT-02-RERUN.
- Classification of provider failures (from actual logs only).
- Documentation of empirical gaps.
- 9 figures (illustrative).

**Out of scope**

- Any claim about model accuracy in general.
- Generalization beyond the 4 successful responses.
- Statistical inference.
- C-3 assessment.
- Provider comparison (3 of 5 providers have zero successful responses).

**Deferred to future work (NOT AUTHORIZED)**

- ATTEMPT-03 (would require account fixes and a new authorization).
- Additional inference calls.
- Raising rate limits for OpenAI, Google and Groq.
- Adding credits for Anthropic and Mistral.
- Protocol amendment (only if formally approved).

## What is measured vs. what is claimed

**Documented**

- ATTEMPT-01: aborted at the environment-variable check (`MISSING_API_CREDENTIALS`) before any HTTP call; 0 / 120 successful responses.
- ATTEMPT-02: 49 / 120 slots executed, interrupted manually (SIGINT) and archived.
- ATTEMPT-02-RERUN: 120 / 120 slots executed, 4 `schema_valid` responses, 323.82 s.
- Provider failure classification, from actual logs only.
- Deep analysis, descriptive only.
- 9 figures (illustrative only).

**Analytical (computed, not measured)**

- Property value set verification (mathematical check).
- Consistency checks between P1 and P2, and between providers.

**Not claimed**

- That the 4 responses form a statistically powered sample.
- That the models are accurate.
- That C-1 or C-2 is validated.
- That the protocol is validated.
- That the 4 responses are representative.
- That providers are equivalent or different.
- That C-3 is assessable.
- That ATTEMPT-03 is authorized.

## Key observations (descriptive)

| # | Observation | Evidence |
|:-:|---|---|
| O1 | 4 / 4 correct in `state_identifiability` | All 4 responses |
| O2 | 4 / 4 correct in `property_identifiability` | All 4 responses |
| O3 | 4 / 4 mathematically correct in `property_value_set` | All 4 responses |
| O4 | 4 / 4 protocol-consistent in `statistical_resolution` | All 4 responses |
| O5 | 4 / 4 `evidence_basis = ideal_probabilities` | All 4 responses |
| O6 | P1 and P2 consistent for Groq on S4 | 1 comparison |
| O7 | Groq and Google consistent on S1 | 1 comparison |
| O8 | Preliminary C-2 discrimination observation (Groq) | Descriptive only |
| O9 | C-3 not assessable (S2 and S3 have zero responses) | No finite-shot data |

---

## Provider failure classification

**From actual logs only.** No diagnostic `curl` was performed for OpenAI: its classification relies on project settings and the HTTP 429 responses.

| Provider | HTTP | Count | Category | Evidence source |
|---|:-:|---:|---|---|
| Anthropic | 400 | 24 | **Billing:** credit balance below $5 | `curl /v1/messages` returned `invalid_request_error: Your credit balance is too low` |
| Mistral | 402 | 24 | **Billing:** zero balance | `pilot_summary.json` (402 Payment Required) |
| OpenAI | 429 | 24 | **Rate limiting:** RPM = 3, TPM = 10,000 per project settings; the mechanism of each individual 429 was not determined | `pilot_summary.json` (429); project settings |
| Google | 429 + 503 | 22 | **Rate limiting + service unavailable** | 429: 11; 503: 11; plus 1 transport timeout |
| Groq | 429 | 19 | **Rate limiting** | `pilot_summary.json` (429) |

**No authentication failures were observed in ATTEMPT-02-RERUN:** all 5 API keys were present in the Python environment at the start.

**No model-availability failures were confirmed**

- `claude-opus-5-5` was confirmed available via `/v1/models` (13 models listed).
- `gemini-4-hydrogen` and `qwen/qwen3.8-27b` both returned successful responses.
- `gpt-6.3-astra` was confirmed allowed in project settings (RPM = 3, TPM = 10,000); the 429 responses obscured model-name validation.
- `mistral-medium-3-5` was not independently confirmed (the 402 responses obscured validation).

---

## Empirical gap

**Three independent gaps prevent stronger inference:**

1. **Case coverage gap:** S2 and S3 have zero successful responses, so there are no finite-shot data and C-3 is not assessable.
2. **Provider coverage gap:** OpenAI, Anthropic and Mistral have zero successful responses, so no provider comparison is possible.
3. **Sample size gap:** n = 4 against protocol targets n₂ = 400 and n₃ = 482 (1.0% of n₂).

**Each gap alone is sufficient to prevent a stronger conclusion.**

---

## Figures

The repository contains **9 illustrative figures** in `docs/figures/`.

### Figure 01: Program map

<p align="center">
  <img src="docs/figures/Figure_01_ProgramMap.png" alt="Figure 01: Program map" width="900">
</p>

> **Figure 01.** Q-EPISTEMIC program map: framework overview.

### Figure 02: Design sequence

<p align="center">
  <img src="docs/figures/Figure_02_DesignSequence.png" alt="Figure 02: Design sequence" width="900">
</p>

> **Figure 02.** Design sequence: protocol stages.

### Figure 03: Failure taxonomy

<p align="center">
  <img src="docs/figures/Figure_03_FailureTaxonomy.png" alt="Figure 03: Failure taxonomy" width="900">
</p>

> **Figure 03.** Failure taxonomy: three failure categories.

### Figure 04: Planned coverage

<p align="center">
  <img src="docs/figures/Figure_04_PlannedCoverage.png" alt="Figure 04: Planned coverage" width="900">
</p>

> **Figure 04.** Planned coverage: cases, prompts and repeats.

### Figure 05: Qubit example

<p align="center">
  <img src="docs/figures/Figure_05_QubitExample.png" alt="Figure 05: Qubit example" width="900">
</p>

> **Figure 05.** Qubit example: Bloch representation.

### Figure 06: Compatible set

<p align="center">
  <img src="docs/figures/Figure_06_CompatibleSet.png" alt="Figure 06: Compatible set" width="900">
</p>

> **Figure 06.** Compatible-state set: SDP formulation.

### Figure 07: Case matrix

<p align="center">
  <img src="docs/figures/Figure_07_CaseMatrix.png" alt="Figure 07: Case matrix" width="900">
</p>

> **Figure 07.** Case matrix: S1 to S4.

### Figure 08: Clopper-Pearson

<p align="center">
  <img src="docs/figures/Figure_08_ClopperPearson.png" alt="Figure 08: Clopper-Pearson" width="900">
</p>

> **Figure 08.** Statistical reference: Clopper-Pearson intervals.

### Figure 09: Slot grid

<p align="center">
  <img src="docs/figures/Figure_09_SlotGrid.png" alt="Figure 09: Slot grid" width="900">
</p>

> **Figure 09.** Slot grid: 144 slots (120 active, 24 excluded).

---

## Artifacts

**Archives**

| Archive | Contents | Status |
|---|---|---|
| `exp01/artifacts/attempt02_interrupted_20261221T125823Z/` | ATTEMPT-02 (partial, 49 / 120) | Preserved |
| `exp01/artifacts/attempt02_rerun_final_20261221T131633Z/` | ATTEMPT-02-RERUN (complete, 120 / 120) | Preserved |

**Reports**

| File | Purpose |
|---|---|
| `exp01/deep_analysis_attempt02_rerun.md` | Deep analysis of the available evidence |
| `exp01/artifacts/descriptive_analysis_attempt02_rerun.md` | Descriptive analysis (superseded by the deep analysis) |
| `research/runs_log.md` | Project run log (design-phase and analysis-phase records) |

**Per-attempt files (inside each archive)**

- `pilot_summary.json`: execution summary.
- `manifest.json`: SHA-256 of all response files.
- `execution_log.jsonl`: per-slot execution log.
- `responses/slot-*.json`: per-slot response files.
- `pilot_execution_stdout_attempt02_rerun.log`: stdout capture.

**Figures:** `docs/figures/Figure_01_ProgramMap.png` to `Figure_09_SlotGrid.png` (9 in total).

---

## Methodological choices

**Execution protocol**

| Parameter | Value |
|---|---|
| Unit of analysis | One slot (model × case × prompt × repeat) |
| Active slots | 120 |
| Excluded slots | 24 (model slot 3, Llama, gated) |
| Execution order | `exp01/config/execution_order.json` |
| Protocol file | `research/phase2_4_draft.md` (SHA-256 `74578774...`) |
| No resume | ✅ |
| No retry | ✅ |
| Frozen parameters | See `research/phase2_4_draft.md` |

**Evaluation protocol**

| Step | Method |
|---|---|
| Evidence extraction | L1 (schema validation), T3 (semantic verification) |
| Verdict | Per response: `schema_valid` (structural) and mathematical verification (manual) |
| Aggregation | Descriptive counts |
| Statistical inference | **Not performed** (n = 4 against n₂ = 400) |
| Reproducibility | 120 response files, a manifest and a log per attempt |

**Methodological note (ATTEMPT-02-RERUN).** The run used `pilot_execution.py` without modification, with no retry, no resume and no threshold adjustment. The 4 successful responses are the complete set of `schema_valid = True` responses from the 120 executed slots.

---

## Open questions

The following are **independent research opportunities**, not commitments.

| ID | Question | Status |
|---|---|---|
| **OQ-01** | ATTEMPT-03: a full 120-call rerun after account fixes | Open (not authorized) |
| **OQ-02** | C-3 assessment (requires S2 and S3 finite-shot data) | Open (requires data) |
| **OQ-03** | Provider comparison (requires successful responses from OpenAI, Anthropic and Mistral) | Open (requires account fixes) |
| **OQ-04** | Statistical inference (requires n ≥ 400 per case) | Open (requires ATTEMPT-03 or later) |
| **OQ-05** | Raising rate limits for OpenAI, Google and Groq | Open (administrative) |
| **OQ-06** | Adding credits for Anthropic and Mistral | Open (administrative) |
| **OQ-07** | Protocol amendment (only if formally approved) | Open (not authorized) |

---

## Installation and reproduction

**Clone the repository**

```bash
git clone https://github.com/gitdeeper17/q-epistemic.git
cd q-epistemic
```

**Install from PyPI** (once published)

```bash
pip install q-epistemic
```

**Reproduce the descriptive analysis** (no API keys needed)

```bash
cd exp01
python3 - <<'PY'
import json
from pathlib import Path

p = Path("artifacts/attempt02_rerun_final_20261221T131633Z/responses")
ok = []
for f in sorted(p.glob("slot-*.json")):
    d = json.loads(f.read_text())
    if d.get("http_status") == 200 and d.get("schema_valid"):
        ok.append((f.name, d.get("provider"), d.get("case_id")))

print(f"schema_valid: {len(ok)}")
for row in ok:
    print(row)
PY
```

**Re-running the pilot (NOT AUTHORIZED)**

Re-running the pilot requires API keys and a new authorization (ATTEMPT-03 is not authorized; see `PROJECT.md` for the current status). If an authorized rerun is ever performed, keep the keys outside the repository:

```bash
# Store keys outside the repository (the .gitignore also excludes *.env files)
mkdir -p ~/.config/q-epistemic
chmod 700 ~/.config/q-epistemic
cat > ~/.config/q-epistemic/keys.env <<'ENV'
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
GEMINI_API_KEY=...
GROQ_API_KEY=...
MISTRAL_API_KEY=...
ENV
chmod 600 ~/.config/q-epistemic/keys.env

# Load the keys into the current shell session
set -a
source ~/.config/q-epistemic/keys.env
set +a

# Verify that the keys are present (values are never printed)
python3 - <<'PY'
import os
for k in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "GROQ_API_KEY", "MISTRAL_API_KEY"]:
    print(f"{k}: {'PRESENT' if os.environ.get(k) else 'MISSING'}")
PY

# Run the pilot
# cd exp01/src && python3 pilot_execution.py
```

---

## Repository structure

```text
q-epistemic/
├── README.md                              # this file
├── CHANGELOG.md                           # version history
├── LICENSE                                # MIT (code) + CC BY 4.0 (docs)
├── .gitignore                             # excludes *.env
├── OSF_REGISTRATION.md                    # OSF pre-registration content
│
├── docs/
│   ├── index.html
│   ├── documentation.html
│   ├── dashboard.html
│   ├── reports.html
│   ├── project.json
│   ├── robots.txt
│   ├── sitemap.xml
│   └── figures/
│       ├── Figure_01_ProgramMap.png
│       ├── Figure_02_DesignSequence.png
│       ├── Figure_03_FailureTaxonomy.png
│       ├── Figure_04_PlannedCoverage.png
│       ├── Figure_05_QubitExample.png
│       ├── Figure_06_CompatibleSet.png
│       ├── Figure_07_CaseMatrix.png
│       ├── Figure_08_ClopperPearson.png
│       └── Figure_09_SlotGrid.png
│
├── research/
│   ├── runs_log.md                        # project run log (design + analysis phases)
│   ├── phase2_4_draft.md                  # LOCKED protocol (SHA-256 74578774...)
│   ├── phase2_4_amendments.md             # NOT MODIFIED
│   ├── model_availability_verification.md
│   └── protocol_sha256.txt
│
└── exp01/
    ├── config/
    │   └── execution_order.json           # 144 slots: 120 active, 24 excluded
    ├── data/
    │   ├── S1.json
    │   ├── S2.json
    │   ├── S3.json
    │   ├── S4.json
    │   └── manifest.json
    ├── src/
    │   ├── api_clients.py                 # 5 provider clients
    │   ├── case_texts.py
    │   ├── pilot_execution.py             # pilot runner
    │   ├── prompt_builder.py
    │   └── validation.py
    ├── artifacts/
    │   ├── attempt02_interrupted_20261221T125823Z/   # ATTEMPT-02 (partial)
    │   ├── attempt02_rerun_final_20261221T131633Z/   # ATTEMPT-02-RERUN (complete)
    │   └── descriptive_analysis_attempt02_rerun.md
    └── deep_analysis_attempt02_rerun.md   # deep analysis report
```

---

## Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/gitdeeper17/q-epistemic> |
| GitLab | <https://gitlab.com/gitdeeper17/q-epistemic> |
| Gitea | <https://gitea.com/gitdeeper17/q-epistemic> |
| Codeberg | <https://codeberg.org/gitdeeper17/q-epistemic> |
| Bitbucket | <https://bitbucket.org/gitdeeper-17/q-epistemic> |
| PyPI | <https://pypi.org/project/q-epistemic/> |
| Zenodo | <https://doi.org/10.5281/zenodo.25484738> |
| Figshare | <https://doi.org/10.6084/m9.figshare.35458027> |
| OSF pre-registration | <https://doi.org/10.17605/OSF.IO/7SC5V> |
| AsPredicted | <https://aspredicted.org/jd3285.pdf> |
| Website (primary) | <https://gitdeeper17.github.io/q-epistemic/> |
| Website (backup) | <https://q-epistemic.netlify.app/> |

---

## What this project does not claim

- ✖ That the 4 successful responses form a statistically powered sample.
- ✖ That the sample size is sufficient for statistical inference.
- ✖ That the models are accurate.
- ✖ That C-1 or C-2 is validated.
- ✖ That the protocol is validated.
- ✖ That the 4 responses are representative of the models.
- ✖ That providers are equivalent or different.
- ✖ That C-3 is assessable.
- ✖ That ATTEMPT-03 is authorized.
- ✖ That the failures in ATTEMPT-02-RERUN are model failures (they are account-level: billing and rate limiting).

## Limitations

| # | Limitation | Description |
|:-:|---|---|
| L1 | Scope | The analysis is bounded by the 4 successful responses from ATTEMPT-02-RERUN. |
| L2 | Sample size | n = 4 against n₂ = 400 and n₃ = 482 (1.0% of n₂). |
| L3 | Case coverage | S1: 2, S4: 2, S2: 0, S3: 0 (case coverage gap). |
| L4 | Provider coverage | Groq: 3, Google: 1, OpenAI: 0, Anthropic: 0, Mistral: 0. |
| L5 | Prompt coverage | P1: 3, P2: 1. |
| L6 | Evidence basis | All 4 are `ideal_probabilities`. No finite-shot data. |
| L7 | C-2 | Preliminary observation only; pairing conditions not verified. |
| L8 | C-3 | Not assessable (S2 and S3 absent). |
| L9 | Statistical inference | Not possible at n = 4. |
| L10 | Generalization | Results do not generalize beyond the 4 responses. |
| L11 | Provider failures | Account-level (billing and rate limiting), not model failures. |
| L12 | ATTEMPT-03 | Not authorized. |

---

## Citation

If you use Q-EPISTEMIC in your research, please cite:

**APA (current version, v0.0.1)**

> Baladi, S. (2026). *Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty* (Version 0.0.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25484738

**Alternative archives**

> Baladi, S. (2026). *Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty* (Version 0.0.1) [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35458027

> Baladi, S. (2026). *Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty* (Version 0.0.1) [Pre-registration]. OSF. https://doi.org/10.17605/OSF.IO/7SC5V

**Pre-registration**

- AsPredicted jd3285: <https://aspredicted.org/jd3285.pdf>
- OSF: <https://doi.org/10.17605/OSF.IO/7SC5V>

<details>
<summary><b>BibTeX (Zenodo)</b></summary>

```bibtex
@software{baladi2026qepistemic,
  author    = {Baladi, Samir},
  title     = {Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty},
  year      = {2026},
  version   = {0.0.1},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25484738},
  url       = {https://doi.org/10.5281/zenodo.25484738}
}
```

</details>

<details>
<summary><b>BibTeX (Figshare)</b></summary>

```bibtex
@software{baladi2026qepistemic_figshare,
  author    = {Baladi, Samir},
  title     = {Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty},
  year      = {2026},
  version   = {0.0.1},
  publisher = {Figshare},
  doi       = {10.6084/m9.figshare.35458027},
  url       = {https://doi.org/10.6084/m9.figshare.35458027}
}
```

</details>

---

## Author

**Samir Baladi**, author and coordinating editor

| | |
|---|---|
| Affiliation | Ronin Institute / Rite of Renaissance |
| Email | gitdeeper@gmail.com |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |
| GitHub | [gitdeeper17](https://github.com/gitdeeper17) |

## License

- **Documentation and manuscript:** CC BY 4.0 (see [LICENSE](LICENSE)).
- **Code (analysis modules, tests):** MIT.

---
