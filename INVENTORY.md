# Q-EPISTEMIC — Repository Inventory

**Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty**

Version: **0.2.0** (PROBE-01 + PROBE-02 completed; paper v0.2.0 released)
Date: 2026-12-22
DOI (Zenodo): [10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326)
DOI (Zenodo, previous v0.0.1): [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738)
DOI (Figshare): [10.6084/m9.figshare.35458027](https://doi.org/10.6084/m9.figshare.35458027)
OSF Preregistration: [10.17605/OSF.IO/7SC5V](https://doi.org/10.17605/OSF.IO/7SC5V)
AsPredicted: [jd3285](https://aspredicted.org/jd3285.pdf)

---

## Version history

| Version | Date | Additions | DOI |
|---|---|---|---|
| **v0.2.0** | 2026-12-22 | PROBE-01, PROBE-02, 4-layer taxonomy, paper v0.2.0, README v0.2.0 | [10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326) |
| v0.0.1-dev | 2026-12-21 | ATTEMPT-01/02/02-RERUN, deep analysis, 9 figures, design paper | [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738) |

---

## Root documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview, status, findings F1–F4 (v0.2.0 note + v0.0.1 content) |
| `README.md.bak.before_v020_addition` | Archived v0.0.1 README |
| `PROJECT.md` | Full project charter |
| `CHANGELOG.md` | Version history (v0.0.1-dev → v0.2.0) |
| `OSF_REGISTRATION.md` | OSF pre-registration content |
| `CITATION.cff` | Citation metadata (v0.2.0, DOI 10.5281/zenodo.25524326) |
| `AUTHORS.md` | Author and affiliation |
| `CONTRIBUTING.md` | Contribution guidelines |
| `SECURITY.md` | Security policy |
| `INSTALL.md` | Installation / reproducibility |
| `DEPLOY.md` | Deployment / publication policy |
| `ENVIRONMENT.md` | Environment / dependency notes |
| `INVENTORY.md` | This file |
| `LICENSE` | Split license (CC BY 4.0 + MIT) |
| `.gitignore` | Git ignore rules (includes `*.env`, `*.bak`, `*.bak.*`) |

---

## Paper

| Path | Purpose |
|------|---------|
| `paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.pdf` | **Paper v0.2.0** — 20 pages, 25 refs, 118K |
| `paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.md` | Paper v0.2.0 — Markdown source |
| `paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.html` | Paper v0.2.0 — Rendered HTML (CSS embedded) |
| `paper/v0.2.0/style.css` | Typography |
| `paper/QEPISTEMIC_Design_Paper_v0.0.1-dev.pdf` | Paper v0.0.1 — Design-stage paper (1.7MB) |
| `paper/md/` | Paper v0.0.1 source sections |

**Paper v0.2.0 metadata:**
- Title: *Schema Validity Is Not Semantic Accuracy: Evidence from Structured LLM Outputs on Quantum Measurement Uncertainty*
- Author: Samir Baladi (ORCID 0009-0003-8903-0029)
- DOI: 10.5281/zenodo.25524326
- Pages: 20
- References: 25
- PDF SHA-256: `7ec8834b9609cfc59b94e6008ef50ab3b43449f4fb42e2409ad0b2a1349eb915`

---

## Integrity

| Path | Purpose |
|------|---------|
| `integrity/SHA256SUMS` | **Comprehensive checksums** — 44 files (protocol, paper, probes, code, docs) |
| `integrity/SHA256SUMS.protocol_only.bak` | Archived: protocol-only checksums (8 files) |
| `integrity/SHA256SUMS.bak.before_citation_update` | Archived before CITATION update |
| `integrity/README.md` | Verification instructions |

**Verification:** `sha256sum -c integrity/SHA256SUMS` → 44/44 OK

---

## Research documentation

| Path | Purpose |
|------|---------|
| `research/runs_log.md` | Project run log (design + analysis phases) |
| `research/phase1_literature_review.md` | Phase 1 review |
| `research/ndd-01.md` | Novelty Defense Document |
| `research/ndd-02.md` | Phase 1 → Phase 2 transition |
| `research/phase2_1_state_matrix.md` | State Matrix Specification |
| `research/phase2_2_scoring_design.md` | Scoring Design |
| `research/phase2_3_design.md` | Sample-size, model, prompt, pilot-scale |
| `research/phase2_4_draft.md` | **LOCKED protocol** (SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`) |
| `research/phase2_4_amendments.md` | **NOT MODIFIED** — no amendment |

---

## exp01 — Phase 2.4 (locked) — ATTEMPT-01/02/02-RERUN

| Path | Purpose |
|------|---------|
| `exp01/research/phase2_4_draft.md` | LOCKED protocol (copy) |
| `exp01/research/phase2_4_amendments.md` | NOT MODIFIED |
| `exp01/research/protocol_sha256.txt` | SHA-256 record |
| `exp01/research/protocol_v0.2.0.md` | Amendment 001 (stratified design) |
| `exp01/research/amendment_001_attempt_03.md` | Amendment 001 (text) |
| `exp01/research/amendment_validation_report.md` | 6 validation conditions |
| `exp01/research/stratified_design.md` | Strata A/B/C |
| `exp01/research/model_availability_verification.md` | Model availability verification |
| `exp01/config/execution_order.json` | 144 slots: 120 active, 24 excluded |
| `exp01/config/provider_model_mapping.json` | Provider → model mapping (Strata A/B/C) |
| `exp01/data/S1.json` | Case S1 |
| `exp01/data/S2.json` | Case S2 |
| `exp01/data/S3.json` | Case S3 |
| `exp01/data/S4.json` | Case S4 |
| `exp01/data/manifest.json` | Data manifest |
| `exp01/src/api_clients.py` | 5 provider clients (OpenAI, Anthropic, Google, Groq, Mistral) |
| `exp01/src/case_texts.py` | Case text definitions |
| `exp01/src/pilot_execution.py` | Pilot runner |
| `exp01/src/prompt_builder.py` | Prompt builder (P1, P2) |
| `exp01/src/validation.py` | Protocol validation (SHA-256 check) |
| `exp01/src/test_non_inference.py` | Non-inference tests |
| `exp01/deep_analysis_attempt02_rerun.md` | Deep analysis of available evidence |

**ATTEMPT-02-RERUN results:** 120/120 executed, 4 schema_valid (Groq: 3, Google: 1). Verdict: INSUFFICIENT_DATA.

**Attempts:**
| Attempt | Date (UTC) | Status | Executed | schema_valid |
|---|---|---|---|---|
| ATTEMPT-01 | 2026-12-21 12:30 | ABORTED — MISSING_API_CREDENTIALS | 0/120 | 0 |
| ATTEMPT-02 | 2026-12-21 12:51 | INTERRUPTED (SIGINT) | 49/120 | 6 |
| ATTEMPT-02-RERUN | 2026-12-21 12:59–13:05 | COMPLETE | 120/120 | 4 |
| ATTEMPT-03 | — | NOT AUTHORIZED | — | — |

---

## exp02 — PROBE-01 + PROBE-02

| Path | Purpose |
|------|---------|
| `exp02/probe/probe_manifest.json` | PROBE-01 manifest (25 calls) |
| `exp02/probe/probe_manifest_02.json` | PROBE-02 manifest (10 calls) |
| `exp02/probe/probe_inputs.json` | Frozen inputs (P1 + cases + schema) |
| `exp02/probe/probe_clients.py` | 4 new provider clients (SambaNova, Cohere, OpenRouter, Cloudflare) |
| `exp02/probe/probe_runner.py` | PROBE-01/02 runner |
| `exp02/probe/generate_probe_inputs.py` | Frozen inputs generator |
| `exp02/probe/test_probe_clients.py` | Local tests for probe_clients |
| `exp02/probe/PROBE-01_AUTHORIZATION.md` | PROBE-01 owner authorization (signed) |
| `exp02/probe/PROBE-02_AUTHORIZATION.md` | PROBE-02 owner authorization (signed) |
| `exp02/probe/PROBE-01_REPORT_v1.md` | PROBE-01 epistemic audit |
| `exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md` | PROBE-01 provider triage |
| `exp02/probe/PROBE-02_FAILURE_TAXONOMY_v1.md` | **4-layer failure taxonomy** |
| `exp02/probe/PROBE-02_REPORT_v1.md` | PROBE-02 report |
| `exp02/probe/results/PROBE-01_results.jsonl` | PROBE-01 raw results (25 calls) |
| `exp02/probe/results/PROBE-01_summary.json` | PROBE-01 summary |
| `exp02/probe/results/PROBE-02_results.jsonl` | PROBE-02 raw results (10 calls) |
| `exp02/probe/results/PROBE-02_summary.json` | PROBE-02 summary |

**PROBE-01 results:**
| Provider | Calls | HTTP 200 | Schema valid | Primary failure |
|---|---:|---:|---:|---|
| Cloudflare | 5 | 5 | 4 | 1 schema_mismatch (S2) |
| Groq | 5 | 1 | 1 | 4 × 429 (OTPM) |
| SambaNova | 5 | 0 | 0 | 402 billing + 429 demand |
| Cohere | 5 | 0 | 0 | 404 model removed |
| OpenRouter | 5 | 0 | 0 | 400 invalid model ID |
| **TOTAL** | **25** | **6** | **5** | — |

**PROBE-02 results:**
| Provider | Calls | HTTP 200 | Schema valid | Parse error | HTTP 429 |
|---|---:|---:|---:|---:|---:|
| Cloudflare | 5 | 5 | 4 | 0 | 0 |
| Groq | 5 | 2 | 1 | 1 | 3 |
| **TOTAL** | **10** | **7** | **5** | **1** | **3** |

**Cloudflare determinism:** schema_valid matches across PROBE-01 and PROBE-02 for all 5 slots (S1, S2, S3, S4, S1r).

---

## Findings F1–F4

| # | Finding | Evidence |
|:-:|---|---|
| **F1** | Schema validity is not semantic accuracy | Cloudflare: 4/5 schema_valid, 1/5 semantically correct |
| **F2** | Reasoning Budget Exhaustion (TRUNCATION_CUTOFF) | Groq call 7: finish_reason=length, content="", reasoning_tokens=2000 |
| **F3** | Cloudflare determinism across probes | 5/5 slots match exactly |
| **F4** | Provider heterogeneity is large | 4 of 5 providers 0/5 HTTP 200 |

**Four-layer failure taxonomy** (see `PROBE-02_FAILURE_TAXONOMY_v1.md`):
- Layer 1 — Transport
- Layer 2 — Generation
- Layer 3 — Schema
- Layer 4 — Semantic

---

## ATTEMPT-03

| Path | Purpose |
|------|---------|
| `ATTEMPT-03_CAPACITY_ASSESSMENT.md` | Capacity assessment (v0.0.2 — corrected) |
| `ATTEMPT-03_DESIGN_REVIEW.md` | Design review (v0.0.1) |

**Status:** NOT AUTHORIZED. PROBE-03a / PROBE-03b: proposed, not authorized.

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
| **Zenodo v0.2.0** | [10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326) | **Current** |
| **Zenodo v0.0.1** | [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738) | Archived ✅ |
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

## Non-claims (v0.2.0)

1. We do NOT claim that any provider is permanently unusable.
2. We do NOT claim that any provider is "broken".
3. We do NOT claim epistemic correctness for any response where semantic accuracy was not manually evaluated.
4. We do NOT merge the four layers into a single success rate.
5. We do NOT reclassify PROBE-01 results.
6. We do NOT infer comprehension from reasoning token count.
7. We do NOT claim ATTEMPT-03 feasibility.
8. We do NOT claim a general capability gap for LLMs outside the frozen prompts, tolerances, and sampling budgets used here.
9. We do NOT claim that schema_valid implies semantic accuracy.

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
