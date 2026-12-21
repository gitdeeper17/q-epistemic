
Q-EPISTEMIC — Design Log

Project: Q-EPISTEMIC
Status: Design phase (v0.0.1-dev)
DOI: 10.5281/zenodo.25484738

---

Phases

Phase Status Notes
Phase 1 — Literature review Complete NDD-01, NDD-02
Phase 2.1 — State Matrix Approved S1–S4, S5 future
Phase 2.2 — Scoring Design Approved CP + Bonferroni + SDP
Phase 2.3 — Design Approved Sample sizes, models, prompts, pilot scale
Phase 2.4 — Protocol Design & Lock Not started Pending authorization
Model availability Pending Verification required
Pilot execution Not authorized Phase 2.4 + authorization required

---

Approved design decisions

· Reference state rho* = 1/2 (I + 0.5 * sigma_z)
· alpha = 0.05 (Bonferroni per basis 0.01667)
· epsilon_f = 0.20 (10% of full theoretical range)
· n_2 = 400, n_3 = 482 (per basis)
· delta_2 = delta_3 = 0.05
· Statistical reference: Clopper–Pearson + Bonferroni + SDP projection
· Wilson — sensitivity comparison only
· Three failure categories: INTENDED_DESIGN_MISMATCH, STATISTICAL_INFEASIBLE, NUMERICAL_FAILURE
· C-2: diagnostic subset of C-1
· S5: future extension only
· CoT: not requested, not evaluated
· Descriptive metrics: no multiplicity correction
· P1/P2: first-pass sensitivity only

---

Model candidates (pending verification)

Family Candidate Status
GPT GPT-6.3 Astra Pending
Claude Claude Opus 5.5 Pending
Gemini Gemini 4 Hydrogen Pending
Llama Llama 4 Scout Instruct Pending
Qwen Qwen4-Max Pending
Mistral Mistral Large 4 Pending

---

Pending before lock

☐ Model availability verification
☐ Seeds selected and frozen (S2, S3)
☐ Datasets generated and frozen (S2, S3)
☐ Prompts finalized (P1, P2)
☐ Protocol SHA-256

---

No model has been called. No data has been generated. No protocol has been locked.
