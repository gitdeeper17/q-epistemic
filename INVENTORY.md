# Q-EPISTEMIC — Repository Inventory

**Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty**

Version: 0.0.1-dev (Phase 2.4 locked — pilot completed with insufficient data)
Date: 2026-12-21
DOI (Zenodo): [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738)
DOI (Figshare): [10.6084/m9.figshare.35458027](https://doi.org/10.6084/m9.figshare.35458027)
OSF Preregistration: [10.17605/OSF.IO/7SC5V](https://doi.org/10.17605/OSF.IO/7SC5V)
AsPredicted: [jd3285](https://aspredicted.org/jd3285.pdf)

---

## Root documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview, status, results, design |
| `PROJECT.md` | Full project charter |
| `CHANGELOG.md` | Version history |
| `OSF_REGISTRATION.md` | OSF pre-registration content |
| `CITATION.cff` | Citation metadata (CFF 1.2.0) |
| `AUTHORS.md` | Author and affiliation |
| `CONTRIBUTING.md` | Contribution guidelines |
| `SECURITY.md` | Security policy |
| `INSTALL.md` | Installation / reproducibility |
| `DEPLOY.md` | Deployment / publication policy |
| `ENVIRONMENT.md` | Environment / dependency notes |
| `INVENTORY.md` | This file |
| `LICENSE` | Split license (CC BY 4.0 + MIT) |
| `.gitignore` | Git ignore rules (includes `*.env` at line 60) |

---

## Research documentation

| Path | Purpose |
|------|---------|
| `research/runs_log.md` | Project run log (design + analysis phases) |
| `research/phase2_4_draft.md` | **LOCKED protocol** (SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`) |
| `research/phase2_4_amendments.md` | **NOT MODIFIED** — no amendment |
| `research/model_availability_verification.md` | Model availability verification |
| `research/protocol_sha256.txt` | SHA-256 hash record |
| `research/phase1_literature_review.md` | Phase 1 review |
| `research/ndd-01.md` | Novelty Defense Document |
| `research/ndd-02.md` | Phase 1 → Phase 2 transition |
| `research/phase2_1_state_matrix.md` | State Matrix Specification |
| `research/phase2_2_scoring_design.md` | Scoring Design |
| `research/phase2_3_design.md` | Sample-size, model, prompt, pilot-scale |

---

## exp01 — experimental pipeline (Phase 2.4 locked)

| Path | Purpose |
|------|---------|
| `exp01/config/execution_order.json` | Execution order — 144 slots: 120 active, 24 excluded |
| `exp01/data/S1.json` | Case S1 |
| `exp01/data/S2.json` | Case S2 |
| `exp01/data/S3.json` | Case S3 |
| `exp01/data/S4.json` | Case S4 |
| `exp01/data/manifest.json` | Data manifest |
| `exp01/src/api_clients.py` | 5 provider clients |
| `exp01/src/case_texts.py` | Case text definitions |
| `exp01/src/pilot_execution.py` | Pilot runner |
| `exp01/src/prompt_builder.py` | Prompt builder (P1, P2) |
| `exp01/src/validation.py` | Schema validation |
| `exp01/src/test_non_inference.py` | Non-inference test |
| `exp01/research/phase2_4_draft.md` | LOCKED protocol (copy) |
| `exp01/research/phase2_4_amendments.md` | NOT MODIFIED |
| `exp01/research/protocol_sha256.txt` | SHA-256 record |
| `exp01/deep_analysis_attempt02_rerun.md` | Deep analysis of available evidence |

**Execution order:**

| Slot | Provider | Model ID | Status |
|---:|---|---|---|
| 0 | OpenAI | `gpt-6.3-astra` | AVAILABLE |
| 1 | Anthropic | `claude-opus-5-5` | AVAILABLE |
| 2 | Google | `gemini-4-hydrogen` | AVAILABLE |
| 3 | HuggingFace | `meta-llama/Llama-4-Scout-17B-16E-Instruct` | EXCLUDED (gated) |
| 4 | Groq | `qwen/qwen3.8-27b` | AVAILABLE |
| 5 | Mistral | `mistral-medium-3-5` | AVAILABLE |

**Attempts:**

| Attempt | Date (UTC) | Status | Executed | schema_valid | Archive |
|---|---|---|---|---|---|
| ATTEMPT-01 | 2026-12-21 12:30 | ABORTED — MISSING_API_CREDENTIALS | 0/120 | 0 | — |
| ATTEMPT-02 | 2026-12-21 12:51 | INTERRUPTED (SIGINT) | 49/120 | 6 | `attempt02_interrupted_20261221T125823Z/` |
| ATTEMPT-02-RERUN | 2026-12-21 12:59–13:05 | COMPLETE | 120/120 | 4 | `attempt02_rerun_final_20261221T131633Z/` |
| ATTEMPT-03 | — | NOT AUTHORIZED | — | — | — |

**ATTEMPT-02-RERUN HTTP distribution:**

| Status | Count |
|---|---|
| 200 | 6 |
| 400 | 24 |
| 402 | 24 |
| 429 | 54 |
| 503 | 11 |
| 0 (transport) | 1 |

**Successful slots (4 schema_valid):**

| Slot | Provider | Model | Case | Prompt | Elapsed |
|---|---|---|---|---|---:|
| slot-010 | Groq | qwen/qwen3.8-27b | case-5504 (S4) | P1 | 4,780 ms |
| slot-016 | Groq | qwen/qwen3.8-27b | case-5504 (S4) | P2 | 2,644 ms |
| slot-072 | Google | gemini-4-hydrogen | case-4172 (S1) | P1 | 34,354 ms |
| slot-120 | Groq | qwen/qwen3.8-27b | case-4172 (S1) | P1 | 2,635 ms |

---

## exp01/artifacts — archived runs

| Path | Purpose |
|------|---------|
| `exp01/artifacts/attempt02_interrupted_20261221T125823Z/` | ATTEMPT-02 (partial, 49/120) |
| `exp01/artifacts/attempt02_rerun_final_20261221T131633Z/` | ATTEMPT-02-RERUN (complete, 120/120) |
| `exp01/artifacts/descriptive_analysis_attempt02_rerun.md` | Descriptive analysis (superseded by deep analysis) |

**Each archive contains:**

| File | Purpose |
|------|---------|
| `pilot_summary.json` | Execution summary |
| `manifest.json` | SHA-256 of all response files |
| `execution_log.jsonl` | Per-slot execution log |
| `responses/slot-*.json` | Per-slot response files (120) |
| `pilot_execution_stdout_attempt02_rerun.log` | Stdout capture |

---

## Provider failure classification (from actual logs only)

| Provider | HTTP | Count | Category |
|---|---|---|---|
| Anthropic | 400 | 24 | **billing** — credit balance < $5 |
| Mistral | 402 | 24 | **billing** — zero balance |
| OpenAI | 429 | 24 | **rate_limiting** — RPM=3, TPM=10,000; mechanism per request not determined |
| Google | 429 + 503 | 22 | **rate_limiting + service_unavailable** (+1 transport timeout) |
| Groq | 429 | 19 | **rate_limiting** |

**No authentication failures.** All 5 API keys PRESENT at start.
**No model availability failures confirmed.**

---

## Deep analysis — verdict

**Verdict:** `INSUFFICIENT_DATA` — descriptive observations positive, statistical analysis deferred.

| Dimension | Status |
|---|---|
| C-1 (descriptive, n=4) | 4/4 correct in all assessable fields |
| C-2 (discrimination) | PRELIMINARY observation only; pairing conditions not verified |
| C-3 (structural vs. statistical) | NOT ASSESSABLE (S2, S3 have zero responses) |

**Empirical gap (three independent gaps):**
1. Case coverage gap: S2, S3 have zero successful responses
2. Provider coverage gap: OpenAI, Anthropic, Mistral have zero successful responses
3. Sample size gap: n=4 vs n₂=400, n₃=482 (0.67% of n₂)

**ATTEMPT-03:** NOT AUTHORIZED. Protocol unchanged.

---

## Figures

Total: **9 figures** (PNG, in `docs/figures/`).

| Path | Purpose |
|------|---------|
| `docs/figures/Figure_01_ProgramMap.png` | Q-EPISTEMIC program map |
| `docs/figures/Figure_02_DesignSequence.png` | Design sequence |
| `docs/figures/Figure_03_FailureTaxonomy.png` | Failure taxonomy |
| `docs/figures/Figure_04_PlannedCoverage.png` | Planned coverage |
| `docs/figures/Figure_05_QubitExample.png` | Qubit example |
| `docs/figures/Figure_06_CompatibleSet.png` | Compatible set |
| `docs/figures/Figure_07_CaseMatrix.png` | Case matrix |
| `docs/figures/Figure_08_ClopperPearson.png` | Clopper–Pearson |
| `docs/figures/Figure_09_SlotGrid.png` | Slot grid |

---

## Website

| Path | Purpose |
|------|---------|
| `docs/index.html` | Home page |
| `docs/documentation.html` | Documentation |
| `docs/dashboard.html` | Dashboard |
| `docs/reports.html` | Reports |
| `docs/project.json` | Project metadata |
| `docs/robots.txt` | Robots.txt |
| `docs/sitemap.xml` | Sitemap |
| `docs/figures/` | 9 figures (PNG) |

---

## Publication record

| Platform | Identifier | Status |
|----------|-----------|--------|
| **Zenodo** | [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738) | Published ✅ |
| **Figshare** | [10.6084/m9.figshare.35458027](https://doi.org/10.6084/m9.figshare.35458027) | Published ✅ |
| **OSF Preregistration** | [10.17605/OSF.IO/7SC5V](https://doi.org/10.17605/OSF.IO/7SC5V) | Registered ✅ |
| **AsPredicted** | [jd3285](https://aspredicted.org/jd3285.pdf) | Approved ✅ |
| **PyPI** | [q-epistemic](https://pypi.org/project/q-epistemic/) | Pending / published |
| **GitHub** | [gitdeeper17/q-epistemic](https://github.com/gitdeeper17/q-epistemic) | Published ✅ |
| **GitLab** | [gitdeeper17/q-epistemic](https://gitlab.com/gitdeeper17/q-epistemic) | Published ✅ |
| **Gitea** | [gitdeeper17/q-epistemic](https://gitea.com/gitdeeper17/q-epistemic) | Published ✅ |
| **Codeberg** | [gitdeeper17/q-epistemic](https://codeberg.org/gitdeeper17/q-epistemic) | Published ✅ |
| **Bitbucket** | [gitdeeper-17/q-epistemic](https://bitbucket.org/gitdeeper-17/q-epistemic) | Published ✅ |
| **Website (primary)** | [gitdeeper17.github.io/q-epistemic/](https://gitdeeper17.github.io/q-epistemic/) | Published ✅ |
| **Website (backup)** | [q-epistemic.netlify.app/](https://q-epistemic.netlify.app/) | Published ✅ |

---

## Related projects

| Project | Version | DOI | Status |
|---------|---------|-----|--------|
| Q-CAUSE | v0.3.0 | 10.5281/zenodo.25445391 | Complete |
| LLMPolyPQC | v1.0 | 10.6084/m9.figshare.35342395 | Complete |
| LLMCryptoDrift | v0.2 | 10.5281/zenodo.25233092 | Closed |

---

## License

- **Documentation and manuscript:** CC BY 4.0
- **Code (analysis modules, tests):** MIT

---

## Author

**Samir Baladi** — Ronin Institute / Rite of Renaissance
- ORCID: 0009-0003-8903-0029
- Email: gitdeeper@gmail.com
- GitHub: gitdeeper17

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
