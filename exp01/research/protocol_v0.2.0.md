# Q-EPISTEMIC — Protocol v0.2.0

**Status:** AMENDED — PENDING VALIDATION — NOT EXECUTABLE
**Date:** 2026-12-22
**Based on:** Phase 2.4 (SHA-256 74578774...)
**Amendment:** 001

---

## 1. Purpose

This document is the amended protocol for ATTEMPT-03. It preserves the original Phase 2.4 protocol's mathematical content and adds the stratified design.

---

## 2. What is unchanged

| Element | Status |
|---|---|
| C-1 (property identifiability) | Unchanged |
| C-2 (state/property discrimination) | Unchanged |
| C-3 (structural vs. statistical) | Unchanged |
| Case matrix (S1–S4) | Unchanged |
| Reference framework (SDP, Clopper-Pearson, Bonferroni) | Unchanged |
| Thresholds (α, ε_f, n₂, n₃) | Unchanged |
| Failure categories | Unchanged |
| Mathematical definitions | Unchanged |

---

## 3. What is amended

### 3.1 Providers and models

**Original:** 5 paid providers, 5 original models.

**Amended:** Stratified design — Strata A, B, C. See `stratified_design.md`.

| Stratum | Content |
|---|---|
| A | Original models, if available free |
| B | Free alternative models |
| C | Providers with different interfaces (Cloudflare) |

### 3.2 Slots

**Original:** 120 slots.

**Amended:** TBD — after capacity assessment. See `ATTEMPT-03_CAPACITY_ASSESSMENT.md`.

### 3.3 Analysis

**Original:** Unified analysis.

**Amended:** Stratified analysis. No automatic merge. No cross-stratum comparison. Each stratum analyzed separately.

### 3.4 Schema validity

**Original:** Not assumed.

**Amended:** Not assumed. Measured per model, per provider, per stratum.

### 3.5 Independence unit

**Original:** Slot.

**Amended:** Slot (confirmed). Four distinct numbers:
- API calls.
- Valid responses.
- Independent units.
- Comparisons.

### 3.6 Cost

**Original:** Paid.

**Amended:** Zero (mandatory).

---

## 4. Authorization status

| Action | Status |
|---|---|
| Protocol amendment | AUTHORIZED |
| API calls | NOT AUTHORIZED |
| Probe | NOT AUTHORIZED |
| ATTEMPT-03 | NOT AUTHORIZED |
| Deviation analysis | NOT AUTHORIZED |

---

## 5. Validation gate

See `amendment_validation_report.md` — 6 conditions.

---

## 6. References

- `exp01/research/phase2_4_draft.md` — original protocol
- `exp01/research/amendment_001_attempt_03.md` — amendment 001
- `exp01/research/stratified_design.md` — stratified design
- `exp01/config/provider_model_mapping.json` — provider → model mapping
- `exp01/research/amendment_validation_report.md` — validation report
- `SHA256SUMS` — file hashes

---

**Protocol v0.2.0 — AMENDED — PENDING VALIDATION**
