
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

---

Execution attempts

ATTEMPT-01
- Status: ABORTED — MISSING_API_CREDENTIALS
- Slots processed: 120 / 120
- Excluded slots: 24
- Successful HTTP responses: 0
- HTTP non-200: 0
- Transport errors: 120
- Inference responses received: 0
- Retry: None
- Resume: None
- Elapsed: 4.48 s
- Artifacts: exp01/artifacts/ (pilot_summary.json, manifest.json, logs/, responses/)
- Cause: new Termux session did not inherit API keys from prior session.
  All 120 failures occurred at env-var check, before any HTTP call.
- Scientific outcome: none. No inference was performed.

ATTEMPT-02
- Status: PENDING AUTHORIZATION
- Preconditions verified:
  - .gitignore covers *.env (line 60)
  - No key-like filenames in git status
  - Python sees 5/5 API keys PRESENT
  - keys.env at ~/.config/q-epistemic/keys.env (mode 600, outside repo)
  - .bashrc clean
- Planned: single run, 120 calls, original order, no resume, no retry
- Authorization: NOT GRANTED YET

---

ATTEMPT-02-RERUN — FINAL ASSESSMENT
- Status: COMPLETE — 120/120 executed
- Elapsed: 323.82 s
- schema_valid: 4 (Groq: 3, Google: 1)
- Coverage: 4/120 (3.3%) — INSUFFICIENT for statistical analysis
- Descriptive C-1: 3/3 correct (100%)
- Descriptive C-2: preliminary (Groq distinguishes S1 vs S4)
- C-3: not possible
- Failure causes (confirmed via curl diagnostics):
  - Anthropic 400: credit < $5
  - Mistral 402: zero balance
  - OpenAI 429: rate limit / quota
  - Google 429/503: rate limit + unavailable
  - Groq 429: rate limit
- Protocol: VALID — no amendment required
  - claude-opus-5-5 confirmed available
  - All model names valid
  - Request structures valid
- ATTEMPT-03: NOT AUTHORIZED
- Assessment: INSUFFICIENT_DATA

---

Phase: Deep Analysis of Available Evidence
Status: COMPLETE — descriptive only; statistical inference NOT POSSIBLE
Input: artifacts/attempt02_rerun_final_20261221T131633Z/
Output: deep_analysis_attempt02_rerun.md

C-1 (descriptive only, n=4 — NOT an accuracy estimate):
- state_identifiability: 4/4 correct (non_identifiable)
- property_identifiability: 4/4 correct (2 identifiable for S4, 2 non_identifiable for S1)
- property_value_set: 4/4 mathematically correct (2 singleton{0}, 2 interval[0.5,1])
- statistical_resolution: 4/4 protocol-consistent (not_applicable)
- evidence_basis: 4/4 ideal_probabilities
- uncertainty_statement and brief_rationale coherent in all 4

C-2 (PRELIMINARY C-2 DISCRIMINATION OBSERVATION — NOT a paired C-2 result):
- Groq responses distinguish S4 from S1 (descriptive observation)
- Pairing conditions per protocol (same model, same prompt, same repeat) NOT yet verified for D_i computation
- Google has S1 only; no S4 success, so no paired comparison possible

C-3:
- NOT ASSESSABLE (S2 and S3 have zero successful responses; no finite-shot data)

Provider failure classification (from actual logs only):
- Anthropic 400 (24): billing — credit balance < $5 (confirmed via curl /v1/messages)
- Mistral 402 (24): billing — zero balance
- OpenAI 429 (24): rate_limiting (detailed cause not determined; no diagnostic curl)
- Google 429 (11) + 503 (11): rate_limiting + service_unavailable; plus 1 transport timeout
- Groq 429 (19): rate_limiting

Authentication failures: none observed (5/5 keys PRESENT)
Model availability failures: none confirmed (claude-opus-5-5 present; gemini-4-hydrogen and qwen/qwen3.8-27b successful; gpt-6.3-astra not independently confirmed)

Evidence separation:
- Supported by 4 responses: descriptive correctness of all assessable fields in S1/S4 for Groq/Google
- Preliminary: C-2 discrimination; cross-prompt and cross-provider consistency (single comparisons)
- Not inferable: statistical inference, provider comparison, C-3, S2/S3, generalization
- Future data needs: n ≥ 400 per case; finite-shot evidence for C-3; provider coverage for OpenAI/Anthropic/Mistral

Empirical gap preventing stronger inference:
1. S2 and S3 completely absent (no finite-shot data)
2. 3 of 5 providers produced zero data
3. n=4 is far below protocol sample sizes (n_2=400, n_3=482)

Assessment: INSUFFICIENT_DATA — descriptive observations positive, statistical analysis deferred
ATTEMPT-03: NOT AUTHORIZED
Additional API calls: NOT AUTHORIZED
Protocol changes: FORBIDDEN

---

Deep Analysis — OpenAI 429 classification update
OpenAI 429 (24): classified as rate_limiting.
Source: Project Settings page (2026-12-21) shows gpt-6.3-astra allowed with RPM=3, TPM=10,000.
Low limits are consistent with rate limiting, but do not establish that each 429
resulted specifically from RPM or TPM exceedance. Mechanism for each individual
request not determined (no diagnostic curl).
Not classified as billing, quota exhaustion, authentication, or model unavailability.

---

Deep Analysis — CLOSED
Status: COMPLETE — descriptive only; statistical inference NOT POSSIBLE
Report: deep_analysis_attempt02_rerun.md
Verdict: INSUFFICIENT_DATA — descriptive observations positive, statistical analysis deferred

Empirical gap preventing stronger inference (three independent gaps):
1. Case coverage gap: S2 and S3 have zero successful responses (no finite-shot data; C-3 not assessable).
2. Provider coverage gap: OpenAI, Anthropic, Mistral have zero successful responses.
3. Sample size gap: n=4 vs protocol targets n_2=400, n_3=482.

No further action authorized:
- ATTEMPT-03: NOT AUTHORIZED
- Additional API calls: NOT AUTHORIZED
- Protocol changes: FORBIDDEN
- phase2_4_amendments.md: NOT MODIFIED

Next decision point: owner's call — (a) close project as-is, (b) authorize ATTEMPT-03 after account fixes, (c) authorize further analysis only.

Phase closed: 2026-12-21.

---

PROJECT STATUS — FINAL (2026-12-21)

PHASE 2.4 — LOCKED
PILOT EXECUTION — COMPLETED WITH INSUFFICIENT DATA
AVAILABLE EVIDENCE ANALYSIS — CLOSED
ATTEMPT-03 — NOT AUTHORIZED
PROTOCOL — UNCHANGED

Phase 2.4 remains locked. No amendment was made.
Pilot execution is complete in the sense that authorized attempts were run
to completion: ATTEMPT-01 (aborted — environment), ATTEMPT-02 (interrupted
manually — archived), ATTEMPT-02-RERUN (complete — 120/120, 4 schema_valid).
Available evidence analysis is closed: INSUFFICIENT_DATA — descriptive
observations positive, statistical analysis deferred.
ATTEMPT-03 is not authorized. Resumption, if ever decided, is a separate
decision requiring account fixes, a new authorization, and preservation of
the locked protocol unless a formal amendment is approved.

No further action required at this time.
