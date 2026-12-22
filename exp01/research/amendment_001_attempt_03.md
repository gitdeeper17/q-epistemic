# Phase 2.4 — Protocol Amendments

**Project:** Q-EPISTEMIC
**Version:** v0.2.0-dev
**Date:** 2026-12-22
**Status:** AMENDMENT 001 — NOT VALIDATED FOR EXECUTION
**Author:** Samir Baladi

---

## Amendment 001 — ATTEMPT-03 Stratified Design

### 1. Summary

| Item | Value |
|---|---|
| Amendment ID | 001 |
| Date | 2026-12-22 |
| Status | PENDING VALIDATION |
| Original protocol | `exp01/research/phase2_4_draft.md` |
| Original SHA-256 | `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648` |
| New protocol | `exp01/research/protocol_v0.2.0.md` |
| New SHA-256 | TBD (after validation) |
| Authorization | Protocol amendment granted — API calls NOT granted |

### 2. Reason for amendment

ATTEMPT-02-RERUN produced 4 schema_valid responses out of 120 slots. The verdict was `INSUFFICIENT_DATA`. The hypothesis was not tested; the data were insufficient.

ATTEMPT-03 is a **zero-cost** attempt to produce additional useful evidence. The original protocol assumes paid API access. ATTEMPT-03 requires:

- Free API providers.
- Stratified analysis (to prevent provider dominance).
- Measured `schema_valid` rates (not assumed).
- Explicit statistical independence unit.

### 3. What changes

| Element | Original (Phase 2.4) | Amended (v0.2.0) |
|---|---|---|
| Providers | 5 paid | 5-6 free + 1-2 paid (stratum-separated) |
| Models | 5 original | Original + free alternatives |
| Slots | 120 | TBD after capacity |
| Analysis | Unified | Stratified (Strata A, B, C) |
| Schema_valid assumption | Not assumed | Not assumed |
| Cost | Paid | Zero |
| Independence unit | Slot | Slot (confirmed) |

### 4. What does NOT change

- C-1, C-2, C-3 — unchanged.
- Reference framework (SDP, Clopper-Pearson, Bonferroni) — unchanged.
- Failure categories — unchanged.
- Mathematical definitions — unchanged.
- Thresholds — unchanged (unless a later amendment changes them).

### 5. Constraints

| # | Constraint | Status |
|---:|---|---|
| 1 | Zero cost | Mandatory |
| 2 | Original models priority | Mandatory |
| 3 | Alternative models separate | Mandatory |
| 4 | No automatic merge | Mandatory |
| 5 | Independence unit defined | Mandatory |
| 6 | No schema_valid assumption | Mandatory |
| 7 | SambaNova capacity verified | Mandatory |
| 8 | Original protocol preserved | Mandatory |

### 6. Authorization status

| Action | Status |
|---|---|
| Protocol amendment | AUTHORIZED |
| API calls | NOT AUTHORIZED |
| Probe | NOT AUTHORIZED |
| ATTEMPT-03 | NOT AUTHORIZED |
| Deviation analysis | NOT AUTHORIZED |

### 7. Validation gate

The amended protocol is not ready for execution until:

- [ ] Changes reviewed
- [ ] Call distribution consistency verified
- [ ] Free tier limits verified
- [ ] Model IDs verified
- [ ] New SHA-256 computed
- [ ] Deviations from original protocol documented

### 8. References

- `exp01/research/phase2_4_draft.md` — original protocol (unchanged)
- `exp01/research/protocol_v0.2.0.md` — amended protocol
- `exp01/research/stratified_design.md` — stratified design
- `exp01/config/provider_model_mapping.json` — provider → model mapping
- `exp01/research/amendment_validation_report.md` — validation report
- `SHA256SUMS` — file hashes

---

**Amendment 001 — PENDING VALIDATION**
