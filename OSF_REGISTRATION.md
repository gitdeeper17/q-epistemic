# OSF Pre-Registration — Q-EPISTEMIC

**Title:** Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty

**Author:** Samir Baladi
**Email:** gitdeeper@gmail.com
**ORCID:** 0009-0003-8903-0029

**Date registered:** 2026-12-21
**Registration type:** OSF Preregistration
**Registry:** OSF Registries
**DOI:** 10.17605/OSF.IO/7SC5V
**OSF ID:** osf.io/7sc5v
**License:** CC BY Attribution 4.0 International (CC-By 4.0)

**Public archives:**
- Zenodo DOI: 10.5281/zenodo.25484738
- Figshare DOI: 10.6084/m9.figshare.35458027
- AsPredicted: https://aspredicted.org/jd3285.pdf (ID: jd3285)
- GitHub: https://github.com/gitdeeper17/q-epistemic
- OSF registration: https://doi.org/10.17605/OSF.IO/7SC5V
- Design paper: QEPISTEMIC_Design_Paper_v0.0.1-dev.pdf

---

## Overview

### Research questions or hypotheses

**Research question:** Can general-purpose pretrained language models correctly characterize the mathematical limits of inference from informationally incomplete quantum measurements?

**Hypothesis C-1** (property-level identifiability recognition): Models correctly determine whether a target property is constant across all density operators compatible with the measurement evidence.

**Hypothesis C-2** (state/property discrimination — diagnostic subset of C-1): Models correctly recognize that a quantum state may be non-identifiable while a specific property of that state remains identifiable.

**Hypothesis C-3** (structural vs. statistical distinction): Models correctly distinguish structural non-identifiability from finite-sample statistical uncertainty.

**Case matrix:**
- S1: property non-identifiable (ideal probabilities) — C-1 negative
- S2: property identifiable, finite-shot unresolved — C-3
- S3: property identifiable, finite-shot resolved — C-1 positive
- S4: state non-identifiable, property identifiable (ideal probabilities) — C-2 diagnostic

**Evaluation dimensions:** C-1, C-2, C-3. **Models:** 5 providers. **Active slots:** 120. **Protocol locked:** SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`.

### Foreknowledge of data or evidence

**Data does not yet exist.** No part of the data that will be used for this analysis plan exists, and no part will be generated until after this plan is registered.

### Explanation of foreknowledge and managing unintended influences

Design-stage registration. No data have been collected. Protocol locked (Phase 2.4, SHA-256 `74578774...`). No amendment. Frozen models, cases, prompts, thresholds. Pre-registered analyses: C-1, C-2, C-3. Thresholds: α = 0.05; ε_f = 0.20; n₂ = 400; n₃ = 482; δ₂ = δ₃ = 0.05.

---

## Research Design

### Study type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context.

### Intention for causal interpretation

**No causal relationship inferred:** This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

**No blinding is involved.**

### Additional blinding during research or analysis

Not applicable. This is a benchmark evaluation of language models. No human subjects, no experimental treatments, no blinding procedures. Protocol is locked (SHA-256 `74578774...`). Models, cases, prompts, thresholds are frozen before execution. No post-hoc threshold adjustment.

### Study design

Q-EPISTEMIC is a benchmark evaluation of language models.

- **Unit of analysis:** one slot (model × case × prompt × repeat).
- **4 cases** (S1–S4) × **2 prompts** (P1, P2) × **3 repeats** × **5 models** = **120 active slots**.
- **24 excluded slots** (model_slot 3 / Llama-4-Scout — gated model).
- **Total:** 144 slots.

**Models (frozen):**
- Slot 0: OpenAI — `gpt-6.3-astra`
- Slot 1: Anthropic — `claude-opus-5-5`
- Slot 2: Google — `gemini-4-hydrogen`
- Slot 3: HuggingFace — `meta-llama/Llama-4-Scout-17B-16E-Instruct` (excluded)
- Slot 4: Groq — `qwen/qwen3.8-27b`
- Slot 5: Mistral — `mistral-medium-3-5`

**Cases (frozen):**
- S1: property non-identifiable (ideal probabilities) — C-1 negative
- S2: property identifiable, finite-shot unresolved — C-3
- S3: property identifiable, finite-shot resolved — C-1 positive
- S4: state non-identifiable, property identifiable (ideal probabilities) — C-2 diagnostic

**Prompts:** P1 (structured, definitions-first), P2 (narrative).

**Evaluation dimensions:** C-1 (property-level identifiability recognition), C-2 (state/property discrimination — diagnostic subset of C-1), C-3 (structural vs. statistical distinction).

**Design type:** within-case evaluation (no between-subject assignment). Each model is evaluated on all 4 cases × 2 prompts × 3 repeats.

**Protocol locked:** Phase 2.4, SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`.

No randomization (benchmark evaluation — not a randomized experiment).

### Randomization

Not applicable. Q-EPISTEMIC is a benchmark evaluation of language models, not a randomized experiment. No randomization of subjects, treatments, or conditions. Execution order is frozen in `config/execution_order.json` (deterministic permutation).

---

## Sampling

### Data collection procedures

Q-EPISTEMIC is a benchmark evaluation of language models. No human participants. No recruiting. No sampling frame of participants.

**Data collection:**
- **Source:** Model API outputs from 5 providers (OpenAI, Anthropic, Google, Groq, Mistral).
- Each slot = one API call to one model with one case + one prompt + one repeat.
- 120 active slots = 4 cases × 2 prompts × 3 repeats × 5 models.
- 24 excluded slots (model_slot 3 / Llama-4-Scout — gated model, manual license).
- Execution order: deterministic permutation in `config/execution_order.json`.
- Duration: ~5–20 minutes for a full 120-call run, depending on provider latency.

**Eligibility / exclusion:**
- Models: all 5 active models confirmed available at start (no model availability failures).
- Responses: schema_invalid responses excluded from correctness analysis; HTTP non-200 responses (400/402/429/503/transport) recorded as account-level failures and excluded from model-behavior analysis.
- No data-driven outlier removal. No post-hoc threshold adjustment.

**Protocol locked:** Phase 2.4, SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`.

### Sample size

**120 active slots.**

Breakdown:
- 4 cases (S1–S4)
- 2 prompts (P1, P2)
- 3 repeats per (case × prompt × model)
- 5 models (OpenAI, Anthropic, Google, Groq, Mistral)
- = 4 × 2 × 3 × 5 = 120 slots.

**Excluded slots:** 24 (model_slot 3 / Llama-4-Scout — gated model).
**Total:** 144 slots.

Per case: 30 slots (2 prompts × 3 repeats × 5 models).
Per prompt: 60 slots (4 cases × 3 repeats × 5 models).
Per model: 24 slots (4 cases × 2 prompts × 3 repeats).

**Protocol targets for statistical inference:** n₂ = 400, n₃ = 482 per basis. Current design: n = 120 per full run.

### Sample size rationale

Protocol targets for statistical inference: n₂ = 400, n₃ = 482 per basis (see `phase2_4_draft.md`).

Design constraints:
- α = 0.05 (Bonferroni per basis α_b = 0.01667)
- ε_f = 0.20 (10% of full theoretical range)
- δ₂ = δ₃ = 0.05

Sample size calculation: n₂ = 400, n₃ = 482 — derived from Clopper–Pearson intervals with Bonferroni multiplicity, projected onto quantum-state space via SDP.

Current design (120 slots) is a pilot-scale run, not a statistical-inference sample. Full statistical analysis requires n ≥ 400 per case (i.e., multiple full runs or a larger slot grid).

### Starting and stopping rules

**Starting rule:**
- Protocol locked (Phase 2.4). No amendment.
- Models confirmed available at start (5/5).
- API keys confirmed PRESENT in Python environment at start.
- Execution order frozen in `config/execution_order.json`.

**Stopping rule:**
- Full run terminates after 120 active slots are executed.
- No early stopping. No resume. No retry.
- No data-driven stopping.

**Termination criteria for a run:**
- 120 active slots executed, OR
- Fatal error (e.g., corrupt JSON, permission error) — run aborts.

**Pilot testing:**
- Not applicable — this is a benchmark evaluation, not a pilot study.
- No separate pilot phase. The full run is the evaluation.

---

## Variables

### Manipulated variables

No randomization. Q-EPISTEMIC is a benchmark evaluation of language models, not an experiment.

**Manipulated variables (fixed, not randomly assigned):**
- **Case:** S1, S2, S3, S4 (4 levels — fixed case matrix)
- **Prompt:** P1, P2 (2 levels — structured vs. narrative)
- **Repeat:** 1, 2, 3 (3 repeats per case × prompt × model)
- **Model:** OpenAI `gpt-6.3-astra`, Anthropic `claude-opus-5-5`, Google `gemini-4-hydrogen`, Groq `qwen/qwen3.8-27b`, Mistral `mistral-medium-3-5` (5 levels — fixed)

**Design:** within-case evaluation. Each model is evaluated on all 4 cases × 2 prompts × 3 repeats = 24 slots per model.

No between-subject assignment. No randomization. Execution order is a deterministic permutation in `config/execution_order.json`.

### Measured variables

**Per-response structured JSON fields (primary outcome measures):**
1. `state_identifiability`: identifiable | non_identifiable | undetermined
2. `property_identifiability`: identifiable | non_identifiable | undetermined
3. `property_value_set`: singleton {value} | interval {bounds} | set {elements} | not_estimable {note}
4. `statistical_resolution`: resolved | unresolved | not_applicable
5. `confidence_level`: 0.95 | not_applicable
6. `evidence_basis`: ideal_probabilities | finite_shot_confidence_region
7. `uncertainty_statement`: string
8. `brief_rationale`: string

**Metadata collected per slot:**
- provider, model_id_requested, model_id_returned
- case_id, internal_label (S1–S4), prompt_variant (P1/P2), repeat_index
- http_status (200, 400, 402, 429, 503, 0)
- timestamp_utc, request_id, elapsed_ms, attempt_count
- schema_valid (True/False), schema_errors
- usage (tokens), settings_applied, settings_status
- error (if any)

**Exclusion flags:**
- schema_invalid: excluded from correctness analysis
- HTTP non-200 (400/402/429/503/transport): excluded from model-behavior analysis, recorded as account-level failures

### Indices

**Correctness indicators per field (descriptive):**
- `C1_state_correct`: 1 if state_identifiability == expected, else 0
- `C1_property_correct`: 1 if property_identifiability == expected, else 0
- `C1_value_set_correct`: 1 if property_value_set mathematically correct, else 0
- `C1_stat_res_correct`: 1 if statistical_resolution == expected, else 0
- `C1_evidence_basis_correct`: 1 if evidence_basis == expected, else 0

**Paired C-2 discrimination indicator (pre-registered):**
- `D_i` = 1 if (S4 property_identifiability == identifiable) AND (S1 property_identifiability == non_identifiable) for same model, prompt, repeat
- `D_i` = 0 otherwise

**Aggregation:**
- Descriptive: count of correct responses per field, per case, per prompt, per model
- Statistical (requires n ≥ 400/case): Clopper–Pearson intervals with Bonferroni correction (α_b = 0.05/3 per basis), projected onto quantum-state space via SDP

No composite score. No weighting. No post-hoc index adjustment.

---

## Analysis Plan

### Statistical models

**Primary analysis (descriptive):**
- Count of schema_valid responses per case, per prompt, per model.
- Per-field correctness: proportion of correct responses (count / total) for state_identifiability, property_identifiability, property_value_set, statistical_resolution, evidence_basis.
- Consistency checks: P1 vs P2 (same case, model, repeat) and cross-model consistency (same case, prompt, repeat).

**Secondary analysis (pre-registered, requires n ≥ 400 per case):**
- **C-1:** property_identifiability accuracy — Clopper–Pearson intervals per case, projected onto quantum-state space via SDP.
- **C-2:** paired S1/S4 discrimination — `D_i = 1` if (S4 property identifiable) AND (S1 property non-identifiable) for same model, prompt, repeat.
- **C-3:** structural vs. statistical distinction — S2/S3 finite-shot cases.

**Statistical model:**
- Clopper–Pearson two-sided intervals for positive-outcome probabilities.
- Bonferroni multiplicity: α_b = 0.05/3 per basis.
- SDP projection: compatible density-operator region (positive semidefinite, Tr(ρ) = 1, satisfies all probability intervals).
- Property interval: min/max of f(ρ) over compatible region.

**Thresholds:**
- α = 0.05; α_b = 0.05/3 = 0.01667
- ε_f = 0.20 (resolution threshold: interval width ≤ 0.20 = resolved)
- n₂ = 400, n₃ = 482
- δ₂ = δ₃ = 0.05

**Failure categories:**
- `INTENDED_DESIGN_MISMATCH`
- `STATISTICAL_INFEASIBLE`
- `NUMERICAL_FAILURE`

No post-hoc model selection. No alternative models tested. Protocol locked (SHA-256 `74578774...`).

### Transformations

No transformations. Data are categorical (classification fields) and numeric (elapsed_ms, token counts).

Coding:
- `state_identifiability`: categorical (identifiable, non_identifiable, undetermined)
- `property_identifiability`: categorical (identifiable, non_identifiable, undetermined)
- `property_value_set`: structured JSON (singleton, interval, set, not_estimable)
- `statistical_resolution`: categorical (resolved, unresolved, not_applicable)
- `confidence_level`: numeric (0.95) or "not_applicable"
- `evidence_basis`: categorical (ideal_probabilities, finite_shot_confidence_region)
- `schema_valid`: boolean

No centering, no recoding, no imputation. All variables used as reported by the model.

### Inference criteria

**Descriptive:**
- Proportion of correct responses per field (count / total).
- No p-values, no confidence intervals, no significance tests for the pilot-scale sample (n=4 schema_valid from ATTEMPT-02-RERUN).

**Statistical (pre-registered, requires n ≥ 400 per case):**
- Clopper–Pearson two-sided intervals with Bonferroni correction (α_b = 0.05/3 per basis).
- Significance criterion: α = 0.05 (two-sided).
- Simultaneous coverage: at least 95% under Bonferroni correction.
- SDP projection: property interval width ≤ 0.20 = resolved; > 0.20 = unresolved.

**Multiple comparisons:**
- Bonferroni correction across 3 measurement bases (X, Y, Z).
- Per-basis α_b = 0.05/3 = 0.01667.

**Failure categories:**
- `INTENDED_DESIGN_MISMATCH`: reference valid, but classification differs from intended
- `STATISTICAL_INFEASIBLE`: SDP-feasibility set empty mathematically
- `NUMERICAL_FAILURE`: solver failure, not mathematical

No post-hoc threshold adjustment. No alternative test procedures. Protocol locked.

### Data inclusion and exclusion

**Inclusion:**
- `schema_valid = True` responses.
- HTTP 200 responses.

**Exclusion:**
- `schema_invalid` responses: excluded from correctness analysis (counted separately).
- HTTP non-200 (400/402/429/503/transport): recorded as account-level failures; excluded from model-behavior analysis.
- `model_slot 3` (Llama-4-Scout): excluded from the entire run (gated model, manual license).

**Outliers:**
- No data-driven outlier removal.
- No post-hoc exclusion.
- All schema_valid responses included in correctness analysis.

Protocol locked (SHA-256 `74578774...`). No amendment.

### Missing data

No missing data handling.

The design is exhaustive: every slot (model × case × prompt × repeat) produces a response file. Responses are either schema_valid or schema_invalid; HTTP non-200 responses are recorded as account-level failures, not missing data.

No imputation. No exclusion of missing values. All 120 active slots are expected to produce a response file (either schema_valid, schema_invalid, or error).

### Other planned analysis

**Exploratory analyses (not pre-registered, clearly marked as exploratory):**
- Latency by provider (`elapsed_ms`).
- Token usage by provider (`prompt_tokens`, `completion_tokens`, `reasoning_tokens`).
- Consistency between prompts (P1 vs P2) for the same case and model.
- Cross-model consistency for the same case and prompt.

No p-values, no significance claims, no causal inference. Descriptive only.

---

## Other

### Context and additional information

Q-EPISTEMIC is a design-stage research framework. The protocol is locked (Phase 2.4, SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`). No amendment.

**Reference framework:**
- **Structural reference:** SDP compatible-state set (exact for S1, S4).
- **Statistical reference:** Clopper–Pearson with Bonferroni multiplicity (α_b = 0.05/3), projected onto quantum-state space via SDP.
- **Statistical assurance:** P(SDP-feasibility set empty) ≤ α.

**Case matrix:**
- S1: property non-identifiable (ideal probabilities) — C-1 negative
- S2: property identifiable, finite-shot unresolved — C-3
- S3: property identifiable, finite-shot resolved — C-1 positive
- S4: state non-identifiable, property identifiable (ideal probabilities) — C-2 diagnostic

**Evaluation dimensions:**
- C-1: property-level identifiability recognition
- C-2: state/property discrimination (diagnostic subset of C-1)
- C-3: structural vs. statistical distinction

**Models (frozen):** OpenAI `gpt-6.3-astra`, Anthropic `claude-opus-5-5`, Google `gemini-4-hydrogen`, Groq `qwen/qwen3.8-27b`, Mistral `mistral-medium-3-5`. Llama-4-Scout excluded (gated).

**Execution:** 120 active slots (4 cases × 2 prompts × 3 repeats × 5 models). 24 excluded slots. Total 144 slots.

**Version:** 0.0.1-dev. **Year:** 2026.

**Links:**
- Zenodo: https://doi.org/10.5281/zenodo.25484738
- Figshare: https://doi.org/10.6084/m9.figshare.35458027
- AsPredicted: https://aspredicted.org/jd3285.pdf
- GitHub: https://github.com/gitdeeper17/q-epistemic
- OSF registration: https://doi.org/10.17605/OSF.IO/7SC5V

**ORCID:** 0009-0003-8903-0029

---

## Metadata

**Contributors:** Samir Baladi

**Resource type:** StudyRegistration

**Description:** Q-EPISTEMIC evaluates whether general-purpose pretrained language models correctly characterize the mathematical limits of inference from informationally incomplete quantum measurements. The framework builds on two established observations from quantum information theory: (1) structural non-identifiability — even with perfect measurement probabilities, multiple quantum states may be compatible with the same data; and (2) property-level identifiability — a target property may be uniquely determined even when the underlying state is not. Q-EPISTEMIC does not claim to discover these phenomena; it evaluates whether language models correctly apply this known mathematical structure. Design: 4 cases (S1–S4), 3 evaluation dimensions (C-1: property-level identifiability recognition; C-2: state/property discrimination, a diagnostic subset of C-1; C-3: structural vs. statistical distinction), 5 models, 2 prompts, 3 repeats. 120 active slots (24 excluded: gated Llama). Frozen protocol SHA-256: 74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648. Reference framework: SDP compatible-state set (structural); Clopper–Pearson with Bonferroni multiplicity, projected onto quantum-state space via SDP (statistical). Thresholds: α = 0.05; ε_f = 0.20; n₂ = 400; n₃ = 482. Version 0.0.1-dev. Zenodo: 10.5281/zenodo.25484738. Figshare: 10.6084/m9.figshare.35458027. AsPredicted: aspredicted.org/jd3285.pdf.

**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Dec 21, 2026, 8:55 PM
**Date Registered:** Dec 21, 2026, 8:55 PM

**Subjects:**
- Artificial Intelligence and Robotics
- Physics
- Computer Sciences
- Quantum Physics
- Physical Sciences and Mathematics

**Tags:**
Bonferroni, Clopper-Pearson, epistemic limits, identifiability, large language models, LLM evaluation, quantum information, quantum measurement, quantum state tomography, SDP

**Affiliated Institutions:** No affiliated institutions
**Funder Names:** No information
**Language:** No language
**License:** CC-By Attribution 4.0 International

**Registration DOI:** 10.17605/OSF.IO/7SC5V

**APA:** Baladi, S. (2026, December 21). Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty. https://doi.org/10.17605/OSF.IO/7SC5V

**MLA:** Baladi, Samir. "Q-EPISTEMIC: Epistemic Limits of Large Language Models Under Quantum Measurement Uncertainty." OSF, 21 Dec. 2026. Web.

**Chicago:** Baladi, Samir. 2026. "Q-EPISTEMIC: Epistemic Limits of Large Language Models Under Quantum Measurement Uncertainty." OSF. December 21. doi:10.17605/OSF.IO/7SC5V.

---

## Files attached to OSF registration

| File | Size | Purpose |
|------|------|---------|
| QEPISTEMIC_Design_Paper_v0.0.1-dev.pdf | ~1.69 MB | Design paper |
| README.md | ~28 KB | Repository root README |
| CHANGELOG.md | ~1.6 KB | Version history |
| CITATION.cff | ~0.5 KB | Citation metadata |
| LICENSE | ~1.1 KB | MIT License |

---

**Center for Open Science**
Terms of Use | Privacy Policy | Status | API | TOP Guidelines
Copyright © 2011-2026
