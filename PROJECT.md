# Q-EPISTEMIC — Project Charter

**Project:** Q-EPISTEMIC — Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty
**Version:** 0.0.1-dev
**Status:** Design phase (Phase 2.3 approved)
**Date started:** 2026-12-21
**DOI:** [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738)

---

## 1. Purpose

Q-EPISTEMIC evaluates whether general-purpose pretrained large language models can correctly assess the identifiability of quantum-state properties from informationally incomplete measurements.

The project is a **specialized scientific reasoning evaluation** with potential methodological novelty. It is not a claim of conceptual novelty.

---

## 2. Central question

> Can general-purpose pretrained LLMs correctly characterize the mathematical limits of inference from informationally incomplete quantum measurements?

---

## 3. Scope

### 3.1 Research framework

- **C-1** — Property-level identifiability recognition
- **C-2** — State/property discrimination (diagnostic subset)
- **C-3** — Structural vs. statistical distinction

### 3.2 Reference case matrix

- **S1** — Property non-identifiable (ideal probabilities)
- **S2** — Property identifiable; statistically unresolved
- **S3** — Property identifiable; statistically resolved
- **S4** — State non-ID; property ID (C-2 diagnostic)
- **S5** — Future extension only

### 3.3 Methodological framework

- Structural reference: SDP compatible-state set
- Statistical reference: Clopper–Pearson + Bonferroni + SDP projection
- Three failure categories: `INTENDED_DESIGN_MISMATCH`, `STATISTICAL_INFEASIBLE`, `NUMERICAL_FAILURE`

---

## 4. Non-goals

Q-EPISTEMIC does **not**:
- Claim to discover the mathematical phenomena of state vs. property identifiability
- Develop new SDP methods
- Produce formal mathematical certificates from LLMs
- Evaluate quantum-specialized models
- Rank-order LLMs by general capability
- Claim universal performance across all quantum systems

---

## 5. Phase structure

| Phase | Scope | Status |
|---|---|---|
| Phase 1 | Literature review, novelty defense | ✅ Complete |
| Phase 2.1 | State Matrix Specification | ✅ Approved |
| Phase 2.2 | Scoring Design | ✅ Approved |
| Phase 2.3 | Sample-size, model, prompt, pilot-scale | ✅ Approved |
| Phase 2.4 | Protocol Design & Lock | ⏸️ Not started |
| Model availability | Verification | 🔶 Pending |
| Pilot execution | — | 🔒 Not authorized |

---

## 6. Authorizations

### Authorized
- Design documentation
- Literature review
- Reference framework design

### Not authorized
- Model invocation
- Dataset generation (beyond design documentation)
- Protocol lock (Phase 2.4 only)
- Pilot execution

---

## 7. Governance

- **Frozen protocol:** Only after Phase 2.4 approval
- **No silent retry:** Any failure documented per three-category distinction
- **No post-hoc adjustment:** Sample sizes, thresholds, seeds fixed before any call
- **Full reporting:** Intended and observed reference labels reported separately

---

## 8. Relationship to Q-CAUSE

Q-EPISTEMIC is scientifically independent from Q-CAUSE. The two projects share organizational structure only.

---

## 9. Key documents

| Document | Phase |
|---|---|
| `research/phase1_literature_review.md` | Phase 1 |
| `research/ndd-01.md` | Phase 1 → 2 |
| `research/ndd-02.md` | Phase 1 → 2 |
| `research/phase2_1_state_matrix.md` | Phase 2.1 |
| `research/phase2_2_scoring_design.md` | Phase 2.2 |
| `research/phase2_3_design.md` | Phase 2.3 |

---

## 10. Author

**Samir Baladi** — Ronin Institute / Rite of Renaissance
- Email: gitdeeper@gmail.com
- ORCID: 0009-0003-8903-0029
- GitHub: gitdeeper17
