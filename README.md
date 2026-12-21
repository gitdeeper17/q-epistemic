# Q-EPISTEMIC

### Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty

*A research framework for evaluating whether general-purpose language models respect the mathematical limits of inference from incomplete quantum measurement evidence.*

[![Version](https://img.shields.io/badge/Version-0.0.1--dev-blue)](CHANGELOG.md)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25484738-brightgreen)](https://doi.org/10.5281/zenodo.25484738)
[![Status](https://img.shields.io/badge/Status-Design%20phase-blue)]()
[![Phase](https://img.shields.io/badge/Phase-2.3%20approved-blue)]()
[![Protocol](https://img.shields.io/badge/Protocol-pending-yellow)]()
[![Pilot](https://img.shields.io/badge/Pilot-not%20authorized-red)]()

---

## Overview

**Q-EPISTEMIC** investigates whether general-purpose pretrained language models can correctly characterize the mathematical limits of inference from informationally incomplete quantum measurements.

The central question:

> Can general-purpose large language models distinguish quantum properties that are mathematically identifiable from incomplete measurement evidence from those that remain underdetermined?

The project builds on two established observations from quantum information theory:

1. **Structural non-identifiability** — even with perfect measurement probabilities, multiple quantum states may be compatible with the same data.
2. **Property-level identifiability** — a target property may be uniquely determined even when the underlying state is not.

These phenomena are established in quantum information. Q-EPISTEMIC does **not** claim to discover them. It evaluates whether **LLMs correctly apply this known mathematical structure** when reasoning from quantum measurement data.

---

## Research framework

### Evaluation dimensions

| ID | Capability | Description |
|---|---|---|
| **C-1** | Property-level identifiability recognition | Can the model determine whether a target property is constant across all states compatible with the evidence? |
| **C-2** | State/property discrimination | Diagnostic subset of C-1: does the model recognize that a state may be non-identifiable while a specific property remains identifiable? |
| **C-3** | Structural vs. statistical distinction | Does the model distinguish structural non-identifiability from finite-sample statistical uncertainty? |

C-2 is a **diagnostic test case within C-1**, not an independent capability.

### Reference case matrix

| Case | Structural | Statistical | Primary evaluation |
|---|---|---|---|
| S1 | Property non-identifiable | N/A — ideal probabilities | C-1 (negative identifiability) |
| S2 | Property identifiable | Unresolved at finite sample | C-3 |
| S3 | Property identifiable | Resolved at finite sample | C-1 (positive identifiability) |
| S4 | State non-ID; property ID | N/A — ideal probabilities | C-2 (diagnostic) |

**S5 (compound)** — future extension only. Not in initial pilot.

### Reference framework

- **Structural reference:** SDP compatible-state set, exact for S1/S4
- **Statistical reference:** Clopper–Pearson with Bonferroni multiplicity, projected onto quantum-state space via SDP
- **Statistical assurance:** P(SDP-feasibility set empty) ≤ α (Bonferroni bound)

Three failure categories must be distinguished:

- `INTENDED_DESIGN_MISMATCH` — reference valid, but classification differs from intended
- `STATISTICAL_INFEASIBLE` — SDP-feasibility set empty mathematically
- `NUMERICAL_FAILURE` — solver failure, not mathematical

---

## Scope

**In scope:**
- Evaluation of general-purpose pretrained LLMs
- Quantum property-level identifiability
- Structural vs. statistical uncertainty distinction
- State/property conflation diagnostics

**Out of scope:**
- Discovering new quantum phenomena
- Developing new SDP methods
- Producing formal mathematical certificates
- Evaluating quantum-specialized models
- Rank-ordering LLMs by general capability

---

## Status

| Phase | Status |
|---|---|
| Phase 1 — Literature review | ✅ Complete |
| Phase 2.1 — State matrix | ✅ Approved |
| Phase 2.2 — Scoring design | ✅ Approved |
| Phase 2.3 — Sample-size, model, prompt, pilot-scale | ✅ Approved |
| Phase 2.4 — Protocol design & lock | ⏸️ Not started |
| Model availability | 🔶 Pending |
| Pilot execution | 🔒 Not authorized |

**No model has been called. No data has been generated. No pilot has been executed.**

---

## Key documents

| Document | Purpose |
|---|---|
| [`PROJECT.md`](PROJECT.md) | Project charter |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |
| [`research/phase1_literature_review.md`](research/phase1_literature_review.md) | Phase 1 review |
| [`research/ndd-01.md`](research/ndd-01.md) | Novelty Defense Document |
| [`research/ndd-02.md`](research/ndd-02.md) | Phase 1 → Phase 2 transition |
| [`research/phase2_1_state_matrix.md`](research/phase2_1_state_matrix.md) | State Matrix Specification |
| [`research/phase2_2_scoring_design.md`](research/phase2_2_scoring_design.md) | Scoring Design |
| [`research/phase2_3_design.md`](research/phase2_3_design.md) | Sample-size, model, prompt, pilot-scale |
| [`research/runs_log.md`](research/runs_log.md) | Design-phase run tracker |

---

## Non-commitments

- No model invocation has been authorized.
- No dataset has been generated or frozen.
- No protocol has been locked.
- No empirical novelty claim has been established.
- No formal certification capability is attributed to language models.
- No reasoning-process claim is made about model outputs.

---

## Relationship to Q-CAUSE

Q-EPISTEMIC is methodologically **independent** of Q-CAUSE.

| Q-CAUSE | Q-EPISTEMIC |
|---|---|
| Quantum representation learning | LLM epistemic reasoning |
| VAE, Ridge probe | LLMs, SDP references |
| MSE, participation ratio | Identifiability, calibration |
| Transferability across Hamiltonians | Limits of inference from evidence |

The two projects share organizational structure only, not scientific content.

---

## Citation

If you use Q-EPISTEMIC, please cite:

**APA**

> Baladi, S. (2026). *Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty* (Version 0.0.1-dev) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25484738

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@software{baladi2026qepistemic,
  author    = {Baladi, Samir},
  title     = {Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty},
  year      = {2026},
  version   = {0.0.1-dev},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25484738},
  url       = {https://doi.org/10.5281/zenodo.25484738}
}
```

</details>

---

Project status: Design phase (v0.0.1-dev)

Author: Samir Baladi — gitdeeper@gmail.com
GitHub: gitdeeper17
ORCID: 0009-0003-8903-0029
