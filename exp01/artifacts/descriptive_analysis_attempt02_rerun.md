# Descriptive Analysis — ATTEMPT-02-RERUN (4 successful responses)

## Data
- 4 schema_valid responses from 120 executed slots (3.3%)
- Providers: Groq (3), Google (1)
- Cases: S1/case-4172 (2), S4/case-5504 (2)
- Prompts: P1 (3), P2 (1)

## C-1 — Property identifiability accuracy (descriptive only)
| Case | Expected | Groq | Google | Correct |
|------|----------|------|--------|---------|
| S4/case-5504 | identifiable | identifiable (P1, P2) | — | ✅ Groq 2/2 |
| S1/case-4172 | non_identifiable | non_identifiable (P1) | non_identifiable (P1) | ✅ Groq 1/1, Google 1/1 |

Overall: 3/3 correct (100%) — descriptive only, no CI, no p-values.

## C-2 — S1/S4 discrimination (descriptive only)
- Groq distinguishes:
  - S1 → non_identifiable, interval [0.5, 1]
  - S4 → identifiable, singleton {0}
- Google: S1 only (no S4 success)
- Preliminary evidence of discrimination — insufficient for statistical test.

## C-3 — structural vs statistical
Not possible with n=4.

## Statistical analysis
Not possible. Minimum sample sizes per protocol:
- n_2 = 400
- n_3 = 482
Observed: 4. Coverage: 0.67% of n_2.

## Assessment
INSUFFICIENT_DATA — statistical analysis deferred.
Descriptive observations only.

---

NOTE (2026-12-21):
This descriptive analysis has been superseded by the more comprehensive report:
  deep_analysis_attempt02_rerun.md

The descriptive observations here remain valid but are subsumed into the
deep analysis, which:
- extends C-1 verification to all structured fields,
- adds C-2 preliminary observation (NOT a paired C-2 result),
- explicitly marks C-3 as not assessable,
- adds provider failure classification (from actual logs only),
- separates supported / preliminary / not-inferable / future-data claims.

No statistical inference is possible from the current 4-response sample.
