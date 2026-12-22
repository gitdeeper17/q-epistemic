# Changelog

All notable changes to Q-EPISTEMIC are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.2.0] — 2026-12-22 — PROBE-01 + PROBE-02 + Paper v0.2.0

**DOI:** [10.5281/zenodo.25524326](https://doi.org/10.5281/zenodo.25524326)

### Added

- **PROBE-01**: 25 calls across 5 providers (Cloudflare, Groq, SambaNova, Cohere, OpenRouter).
  - Cloudflare 5/5 HTTP 200, 4/5 schema_valid, 1 schema_mismatch (S2).
  - Groq 1/5 HTTP 200 (4 × 429 OTPM).
  - SambaNova / Cohere / OpenRouter: 0/5 (provider-side failures).
- **PROBE-02**: 10 calls across 2 providers (Cloudflare, Groq) under 12s throttle.
  - Cloudflare 5/5 HTTP 200, 4/5 schema_valid (deterministic with PROBE-01).
  - Groq 2/5 HTTP 200, 1 schema_valid, 1 TRUNCATION_CUTOFF, 3 × 429.
- **Paper v0.2.0**: *Schema Validity Is Not Semantic Accuracy: Evidence from Structured LLM Outputs on Quantum Measurement Uncertainty*.
  - 20 pages, 25 references, A4, PDF.
  - DOI: 10.5281/zenodo.25524326.
  - Files: `paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.{pdf,md,html}`, `style.css`.
- **Four-layer failure taxonomy**: Transport / Generation / Schema / Semantic.
- **New failure mode**: Reasoning Budget Exhaustion (TRUNCATION_CUTOFF).
  - Groq call 7 (S2): `finish_reason=length`, `content=""`, `reasoning_tokens=2000`.
- **Provider triage**: full provider-side root-cause analysis.
- **README v0.2.0 note**: added `> [!NOTE]` block; v0.0.1 content preserved.
- **integrity/ directory**: comprehensive SHA-256 checksums (44 files).
- **CITATION.cff**: updated to 0.2.0, new DOI.

### Changed

- DOI: `10.5281/zenodo.25524326` (was `10.5281/zenodo.25484738` for v0.0.1-dev).
- Version: `0.2.0` (was `0.0.1-dev`).
- `README.md`: added v0.2.0 note (preserving all v0.0.1 content).
- `CITATION.cff`: updated to 0.2.0 with new DOI.
- `SHA256SUMS`: moved to `integrity/SHA256SUMS` and expanded from 8 to 44 files.

### Fixed

- `probe_runner.py` `check_frozen`: use `manifest_path` (was hardcoded), accept any `probe_id`.

### Not changed

- Locked protocol (`exp01/research/phase2_4_draft.md`, SHA-256 `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`).
- Frozen reference cases S1–S4.
- Response schema (`validate_schema_probe01` unchanged).
- ATTEMPT-01/02/02-RERUN results.

### Not authorized

- ATTEMPT-03.
- PROBE-03a / PROBE-03b.

---

## [0.0.1-dev] — 2026-12-21 — Initial design phase

**DOI:** [10.5281/zenodo.25484738](https://doi.org/10.5281/zenodo.25484738)

### Added

- Project initialized
- Project structure (research/, exp01/, docs/, paper/, dist/)
- `README.md` — overview
- `PROJECT.md` — charter
- `CHANGELOG.md` — this file
- `LICENSE` — MIT (code) + CC BY 4.0 (docs)
- `CITATION.cff` — with Zenodo DOI
- `.zenodo.json` — with Zenodo DOI
- `AUTHORS.md`
- `CONTRIBUTING.md`, `SECURITY.md`, `INSTALL.md`, `ENVIRONMENT.md`, `DEPLOY.md`
- `pyproject.toml`
- `.gitignore`, `.pre-commit-config.yaml`

### Design phase documents

- Phase 1: literature review
- Phase 2.1: state matrix (S1–S4, C-1/C-2/C-3)
- Phase 2.2: scoring design
- Phase 2.3: sample sizes, models, prompts
- Phase 2.4: protocol design and lock
  - Locked protocol: `exp01/research/phase2_4_draft.md`
  - SHA-256: `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`
- Paper v0.0.1-dev: *Q-EPISTEMIC: Epistemic Limits of Large Language Models under Quantum Measurement Uncertainty* (design-stage paper).
- ATTEMPT-01 (aborted, missing env vars)
- ATTEMPT-02 (interrupted)
- ATTEMPT-02-RERUN (120/120 executed, 4 schema_valid)
- Deep analysis (descriptive only, INSUFFICIENT_DATA)
- 9 figures
