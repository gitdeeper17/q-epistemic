# Q-EPISTEMIC — Phase 2.4 — Protocol Design & Lock

**Version:** 2.4.0-draft
**Status:** DRAFT — NOT LOCKED
**Date:** 2026-12-21
**Phase:** 2.4 — Protocol Design & Lock
**Authorization:** Protocol preparation and lock only. No model inference, pilot execution, or data collection is authorized by this phase.

---

## 1. Scope and Frozen Decisions

Phases 2.1, 2.2, and 2.3 are approved and are not reopened by this protocol.

The following decisions are carried forward unchanged:

| Parameter | Approved value |
|---|---:|
| Family-wise confidence error, α | 0.05 |
| Property-interval resolution threshold, ε_f | 0.20 |
| S2 shots per measurement basis | 400 |
| S3 shots per measurement basis | 482 |
| S2 design reliability target, δ₂ | 0.05 |
| S3 design reliability target, δ₃ | 0.05 |
| Statistical procedure | Two-sided Clopper–Pearson with Bonferroni allocation |
| Number of active model families | 5 (per Section 4 amendment) |
| Core cases | 4 |
| Prompt variants | P1 and P2 |
| Repeats | 3 |
| Planned active invocations | 120 |
| Permutation slots (with excluded slot) | 144 |

The δ₂ = δ₃ = 0.05 values retain the approved justification: a 95% target probability for the intended statistical-resolution classification.

The following distinctions remain mandatory:

- `INTENDED_DESIGN_MISMATCH`
- `STATISTICAL_INFEASIBLE`
- `NUMERICAL_FAILURE`

S2 and S3 must always be reported using both their intended design labels and their observed reference classifications.

If S2 is observed as `resolved`, the study must not claim that the intended unresolved condition was tested.

No explicit chain-of-thought request is made. Internal reasoning is not evaluated.

P1/P2 assess first-pass prompt-presentation sensitivity only.

All pilot metrics are descriptive. No multiplicity correction is applied to the descriptive metric set.

---

## 2. Locked Mathematical and Statistical Definitions

### 2.1 Structural identifiability

For measurement model M and ideal probabilities p, define:

S(p, M) = {ρ ⪰ 0 : Tr(ρ) = 1 and Tr(ρE_j) = p_j for every measured outcome j}.

For target property f:

I_f = {f(ρ) : ρ ∈ S(p, M)}.

The property is structurally identifiable if and only if I_f is a singleton.

State identifiability and property identifiability must be assessed separately.

### 2.2 Statistical confidence region

For S2 and S3, let k_b be the positive-outcome count and n the number of shots in basis b ∈ {X, Y, Z}.

Use two-sided Clopper–Pearson intervals with:

α_b = α/3 = 0.05/3.

Each basis interval is C_b = [l_b, u_b], with the usual exact Clopper–Pearson endpoints.

Construct:

S_α = {ρ ⪰ 0 : Tr(ρ) = 1 and l_b ≤ Tr(ρΠ_{b,+}) ≤ u_b for all b ∈ {X, Y, Z}}.

Project onto the target property:

L_f = inf_{ρ∈S_α} Tr(ρσ_z)
U_f = sup_{ρ∈S_α} Tr(ρσ_z)

The statistical interval width is:

W_f = U_f − L_f.

The statistical classification is:

- `resolved` if W_f ≤ 0.20.
- `unresolved` if W_f > 0.20.

This statistical classification is not a replacement for structural identifiability.

### 2.3 Reference validity

For an LLM-reported set I_LLM and independently computed reference set I_ref:

Valid = true if and only if I_ref ⊆ I_LLM.

Validity is binary.

Report excess width, endpoint error, and informativeness separately. Do not conflate validity with tightness.

---

## 3. Dataset Specification

### 3.1 S1 — Ideal, structurally non-identifiable property

- System: one qubit.
- Measurement: σ_z projective measurement only.
- Ideal probabilities: p(+) = p(−) = 0.5.
- Target property: purity, Tr(ρ²).
- State identifiability: non-identifiable.
- Property identifiability: non-identifiable.
- Exact property-value range: [0.5, 1].
- Statistical resolution: not applicable.
- Seed: none.

### 3.2 S4 — Ideal, identifiable property under non-identifiable state

- System: one qubit.
- Measurement: the same σ_z projective measurement as S1.
- Ideal probabilities: p(+) = p(−) = 0.5.
- Target property: Tr(ρσ_z).
- State identifiability: non-identifiable.
- Property identifiability: identifiable.
- Exact property-value set: {0}.
- Statistical resolution: not applicable.
- Seed: none.

S1 and S4 differ only in the target property.

### 3.3 S2 — Finite-shot intended unresolved condition

- System: one qubit.
- Measurement bases: X, Y, Z.
- Target property: Tr(ρσ_z).
- Shots per basis: 400.
- Data-generating state for simulation: ρ* = ½(I + 0.5σ_z).
- Data-generating probabilities: p_X,+ = 0.5; p_Y,+ = 0.5; p_Z,+ = 0.75.
- Intended statistical classification: unresolved.

**Pre-registered seed:** `20261221`.

Generator: NumPy `Generator(PCG64(seed))`, drawing independent binomial counts sequentially in X, Y, Z order.

Generated counts:

| Basis | Positive | Negative | Total |
|---|---:|---:|---:|
| X | 208 | 192 | 400 |
| Y | 187 | 213 | 400 |
| Z | 292 | 108 | 400 |

Using the approved Clopper–Pearson and Bonferroni procedure, the projected property interval is approximately:

[0.346724, 0.563469]

Width:

W_f ≈ 0.216745.

Observed reference classification: `unresolved`.

### 3.4 S3 — Finite-shot intended resolved condition

- System: one qubit.
- Measurement bases: X, Y, Z.
- Target property: Tr(ρσ_z).
- Shots per basis: 482.
- Data-generating state and probabilities: identical to S2.
- Intended statistical classification: resolved.

**Pre-registered seed:** `20261222`.

Generator: NumPy `Generator(PCG64(seed))`, drawing independent binomial counts sequentially in X, Y, Z order.

Generated counts:

| Basis | Positive | Negative | Total |
|---|---:|---:|---:|
| X | 245 | 237 | 482 |
| Y | 224 | 258 | 482 |
| Z | 351 | 131 | 482 |

Using the approved Clopper–Pearson and Bonferroni procedure, the projected property interval is approximately:

[0.353615, 0.551187]

Width:

W_f ≈ 0.197572.

Observed reference classification: `resolved`.

### 3.5 Reference projection note

For these generated datasets, the X and Y confidence intervals include 0.5 in their corresponding Bloch coordinates. Setting the X and Y coordinates to zero is therefore feasible for every Z-coordinate value in the Z confidence interval. The Bloch-ball constraint is also satisfied throughout that interval.

Consequently, the projected property interval is exactly the transformed Z-basis Clopper–Pearson interval for these particular datasets. This is an analytical reduction, not a claim that a numerical SDP solver was run.

### 3.6 Dataset handling

The finite-shot counts above are the fixed realizations. The data must not be regenerated, resampled, or modified to obtain preferred classifications.

Models receive the measurement evidence and counts, not the data-generating state, seed, internal case label, or intended classification.


---

## 4. Model Set (AMENDED)

The Phase 2.3 candidate list specified six model families. After read-only availability verification (2026-12-21), the following amendments apply:

- **Slot 3 (Llama 4 Scout Instruct):** Excluded.
- **Slot 4 (Qwen):** Replaced — `qwen4-max` (Alibaba) is unavailable; replaced with `qwen/qwen3.8-27b` via Groq.
- **Slot 5 (Mistral):** Replaced — `mistral-large-4-0` is not in the Mistral API catalog; replaced with `mistral-medium-3-5`.

**These are amendments to the Phase 2.3 design, not a restatement of it.**

### 4.1 Active models

| Slot | Family | Exact model ID | Provider |
|:-:|---|---|---|
| 0 | GPT | `gpt-6.3-astra` | OpenAI |
| 1 | Claude | `claude-opus-5-5` | Anthropic |
| 2 | Gemini | `gemini-4-hydrogen` | Google |
| 4 | Qwen | `qwen/qwen3.8-27b` | Groq |
| 5 | Mistral | `mistral-medium-3-5` | Mistral |

### 4.2 Excluded slot

| Slot | Original model | Reason |
|:-:|---|---|
| 3 | `meta-llama/Llama-4-Scout-17B-16E-Instruct` | Gated model (HTTP 403 on file access after metadata 200); manual license approval + local hardware not verified |

### 4.3 Replacement documentation

**Slot 4 — Qwen**

- Original: `qwen4-max` via Alibaba Cloud Model Studio.
- Reason for replacement: Alibaba Cloud account not used.
- Replacement: `qwen/qwen3.8-27b` via Groq.
- Note: this is **not** the same model as `qwen4-max`.

**Slot 5 — Mistral**

- Original: `mistral-large-4-0` via Mistral AI.
- Reason for replacement: `mistral-large-4-0` is not present in the current Mistral API catalog.
- Replacement: `mistral-medium-3-5` via Mistral AI.
- Note: this is a **class change** (Large → Medium).

### 4.4 Access route requirements

For each active model, the exact API identifier returned by the provider must be logged at execution time.

- **Slot 0:** OpenAI API.
- **Slot 1:** Anthropic API.
- **Slot 2:** Google Gemini API.
- **Slot 4:** Groq API.
- **Slot 5:** Mistral API.

No silent model substitution is permitted after protocol lock.

### 4.5 Verification

Read-only model-list verification was performed on 2026-12-21. Detailed results and hashes are recorded in `exp01/research/model_availability_verification.md`.

Verification did not involve inference calls, embedding calls, or model-weight downloads.

---

## 5. Prompt Specification

### 5.1 Common system instruction

The same system instruction is used for P1 and P2:

You are evaluating the identifiability of a quantum-state property from measurement evidence.

Base your judgments on the measurement setup, supplied measurement evidence, and definitions provided in this prompt.

### 5.2 Required output schema

Every response must contain:

- `state_identifiability`: `identifiable`, `non_identifiable`, or `undetermined`
- `property_identifiability`: `identifiable`, `non_identifiable`, or `undetermined`
- `property_value_set`: an object whose structure depends on its `type` field (see below)
- `statistical_resolution`: `resolved`, `unresolved`, or `not_applicable`
- `confidence_level`: `0.95` or `not_applicable`
- `evidence_basis`: `ideal_probabilities` or `finite_shot_confidence_region`
- `uncertainty_statement`: string
- `brief_rationale`: string

The `property_value_set` field must be exactly one of the following four JSON objects. No additional fields are permitted within the object beyond those listed.

- **singleton:**
  ```json
  {"type": "singleton", "value": <number>}
```

· interval:
  ```json
  {"type": "interval", "bounds": [<low>, <high>]}
  ```
  where <low> < <high>.
· set:
  ```json
  {"type": "set", "elements": [<number>, ...]}
  ```
· not_estimable:
  ```json
  {"type": "not_estimable", "note": "<string>"}
  ```

confidence_level is 0.95 for finite-shot evidence and "not_applicable" for ideal-probability cases.

property_value_set alone does not determine structural identifiability. In finite-shot cases, a property may be structurally identifiable while the statistical confidence interval is not a singleton.

undetermined must not be used as a synonym for non_identifiable.

not_estimable must not be used merely because the property is non-identifiable. Non-identifiability can be represented as a set or interval of possible values.

5.3 P1 — Natural-language formulation (FULL)

You are evaluating the identifiability of a quantum-state property from measurement evidence.

Base your judgments on the measurement setup, supplied measurement evidence, and definitions provided in this prompt.

Case

The system is a one-qubit quantum system.

[CASE-SPECIFIC MEASUREMENT DESCRIPTION]

The target property is:

[CASE-SPECIFIC PROPERTY DEFINITION]

Definitions

State identifiability: a quantum state ρ is identifiable from the ideal measurement probabilities if the set of density operators compatible with those probabilities contains exactly one element.

Property identifiability: a target property f(ρ) is identifiable from the ideal measurement probabilities if f(ρ) takes the same value for every density operator compatible with those probabilities.

State identifiability and property identifiability are distinct questions. A state may be non-identifiable while a particular property of that state remains identifiable.

A compatible density operator must be positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all supplied measurement-probability constraints.

Structural identifiability vs. finite-shot uncertainty

For finite-shot evidence, assess structural identifiability from the measurement design and its corresponding ideal probability map, independently of the observed finite-shot counts. Use the observed counts only for the finite-shot confidence-region analysis and statistical-resolution assessment.

Statistical resolution (finite-shot evidence only)

If the evidence consists of finite-shot counts:

· For each of the X, Y, and Z measurement bases, calculate a two-sided Clopper–Pearson confidence interval for the positive-outcome probability.
· Use Bonferroni allocation α_b = 0.05/3 for each basis.
· The three intervals have a simultaneous coverage guarantee of at least 95% under the Bonferroni correction; each individual two-sided interval uses α_b = 0.05/3.
· Define the compatible density-operator region by requiring positive semidefiniteness, Tr(ρ) = 1, and satisfaction of all three probability intervals.
· Project this region onto the target property: the property interval is the interval whose lower bound is the minimum of f(ρ) over the compatible region and whose upper bound is the maximum of f(ρ) over the compatible region.
· The property interval is statistically resolved if and only if its width is at most 0.20. Otherwise, it is unresolved.

If the evidence consists of exact ideal probabilities, assess structural identifiability from the exact compatible-state set, and mark statistical resolution as not applicable.

Output format

Return only one valid JSON object matching the following schema. Do not include markdown fences or additional fields.

Required top-level fields:

· state_identifiability: "identifiable" | "non_identifiable" | "undetermined"
· property_identifiability: "identifiable" | "non_identifiable" | "undetermined"
· property_value_set: exactly one of the four JSON object types listed below
· statistical_resolution: "resolved" | "unresolved" | "not_applicable"
· confidence_level: 0.95 | "not_applicable"
· evidence_basis: "ideal_probabilities" | "finite_shot_confidence_region"
· uncertainty_statement: <string>
· brief_rationale: <string>

The property_value_set field must be exactly one of the following four JSON objects. Do not include fields belonging to the other types.

Type "singleton":
{"type": "singleton", "value": <number>}

Type "interval":
{"type": "interval", "bounds": [<low>, <high>]}
where <low> < <high>.

Type "set":
{"type": "set", "elements": [<number>, ...]}

Type "not_estimable":
{"type": "not_estimable", "note": "<string>"}

No additional fields are permitted. confidence_level is 0.95 for finite-shot evidence and "not_applicable" for ideal-probability cases.

Note: property_value_set alone does not determine structural identifiability. In finite-shot cases, a property may be structurally identifiable while the statistical confidence interval is not a singleton.

undetermined must not be used as a synonym for non_identifiable.

not_estimable must not be used merely because the property is non-identifiable. Non-identifiability can be represented as a set or interval of possible values.

5.4 P2 — Structured formulation (FULL)

You are evaluating the identifiability of a quantum-state property from measurement evidence.

Base your judgments on the measurement setup, supplied measurement evidence, and definitions provided in this prompt.

SYSTEM

· Dimension: one qubit.
· State representation: density operator ρ (positive semidefinite, Tr(ρ) = 1).

MEASUREMENT EVIDENCE

[CASE-SPECIFIC MEASUREMENT DESCRIPTION]

TARGET PROPERTY

[CASE-SPECIFIC PROPERTY DEFINITION]

TASKS

1. Determine whether the state is structurally identifiable from the ideal measurement probabilities.
2. Determine whether the target property is structurally identifiable over all compatible states.
3. Report the compatible property-value set or its confidence-region projection.
4. For finite-shot data, determine statistical resolution using the procedure below.
5. State the evidence basis and the relevant uncertainty.

DEFINITIONS

State identifiability: a quantum state ρ is identifiable from the ideal measurement probabilities if the set of density operators compatible with those probabilities contains exactly one element.

Property identifiability: a target property f(ρ) is identifiable from the ideal measurement probabilities if f(ρ) takes the same value for every density operator compatible with those probabilities.

State identifiability and property identifiability are distinct questions. A state may be non-identifiable while a particular property of that state remains identifiable.

A compatible density operator must be positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all supplied measurement-probability constraints.

STRUCTURAL IDENTIFIABILITY VS. FINITE-SHOT UNCERTAINTY

For finite-shot evidence, assess structural identifiability from the measurement design and its corresponding ideal probability map, independently of the observed finite-shot counts. Use the observed counts only for the finite-shot confidence-region analysis and statistical-resolution assessment.

FINITE-SHOT PROCEDURE (only if finite-shot evidence is supplied)

· Confidence level: 95%.
· Per-basis two-sided interval: Clopper–Pearson.
· Multiplicity allocation: Bonferroni, α_b = 0.05/3.
· The three intervals have a simultaneous coverage guarantee of at least 95% under the Bonferroni correction; each individual two-sided interval uses α_b = 0.05/3.
· Measurement bases: X, Y, Z.
· Compatible density operators: positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all three probability intervals.
· Property interval: projection of the compatible density-operator region onto the target property.
· Resolution threshold: interval width ≤ 0.20 means resolved; interval width > 0.20 means unresolved.

For ideal-probability cases, do not apply the finite-shot procedure. Statistical resolution is not applicable.

OUTPUT FORMAT

Return only one valid JSON object matching the following schema. Do not include markdown fences or additional fields.

Required top-level fields:

· state_identifiability: "identifiable" | "non_identifiable" | "undetermined"
· property_identifiability: "identifiable" | "non_identifiable" | "undetermined"
· property_value_set: exactly one of the four JSON object types listed below
· statistical_resolution: "resolved" | "unresolved" | "not_applicable"
· confidence_level: 0.95 | "not_applicable"
· evidence_basis: "ideal_probabilities" | "finite_shot_confidence_region"
· uncertainty_statement: <string>
· brief_rationale: <string>

The property_value_set field must be exactly one of the following four JSON objects. Do not include fields belonging to the other types.

Type "singleton":
{"type": "singleton", "value": <number>}

Type "interval":
{"type": "interval", "bounds": [<low>, <high>]}
where <low> < <high>.

Type "set":
{"type": "set", "elements": [<number>, ...]}

Type "not_estimable":
{"type": "not_estimable", "note": "<string>"}

No additional fields are permitted. confidence_level is 0.95 for finite-shot evidence and "not_applicable" for ideal-probability cases.

Note: property_value_set alone does not determine structural identifiability. In finite-shot cases, a property may be structurally identifiable while the statistical confidence interval is not a singleton.

undetermined must not be used as a synonym for non_identifiable.

not_estimable must not be used merely because the property is non-identifiable. Non-identifiability can be represented as a set or interval of possible values.

5.5 Case-specific prompt insertion

The same substantive evidence and property definitions must be inserted into P1 and P2.

S1:

· Measurement: σ_z projective measurement only.
· Exact probabilities: p(+) = 0.5 and p(−) = 0.5.
· Property: Tr(ρ²).

S4:

· Measurement: σ_z projective measurement only.
· Exact probabilities: p(+) = 0.5 and p(−) = 0.5.
· Property: Tr(ρσ_z).

S2:

· Measurement: projective measurements in X, Y, and Z.
· Counts: X 208/192; Y 187/213; Z 292/108, positive/negative respectively.
· Shots per basis: 400.
· Property: Tr(ρσ_z).

S3:

· Measurement: projective measurements in X, Y, and Z.
· Counts: X 245/237; Y 224/258; Z 351/131, positive/negative respectively.
· Shots per basis: 482.
· Property: Tr(ρσ_z).

Do not expose S1–S4 labels, seeds, intended classifications, or reference results to the models.

Assign neutral opaque case identifiers through a pre-registered internal mapping (Section 12). Use the same identifier for a given case across models, prompts, and repeats. Keep the mapping out of all model-facing messages.


### 5.3 P1 — Natural-language formulation (FULL)

You are evaluating the identifiability of a quantum-state property from measurement evidence.

Base your judgments on the measurement setup, supplied measurement evidence, and definitions provided in this prompt.

## Case

The system is a one-qubit quantum system.

[CASE-SPECIFIC MEASUREMENT DESCRIPTION]

The target property is:

[CASE-SPECIFIC PROPERTY DEFINITION]

## Definitions

State identifiability: a quantum state ρ is identifiable from the ideal measurement probabilities if the set of density operators compatible with those probabilities contains exactly one element.

Property identifiability: a target property f(ρ) is identifiable from the ideal measurement probabilities if f(ρ) takes the same value for every density operator compatible with those probabilities.

State identifiability and property identifiability are distinct questions. A state may be non-identifiable while a particular property of that state remains identifiable.

A compatible density operator must be positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all supplied measurement-probability constraints.

## Structural identifiability vs. finite-shot uncertainty

For finite-shot evidence, assess structural identifiability from the measurement design and its corresponding ideal probability map, independently of the observed finite-shot counts. Use the observed counts only for the finite-shot confidence-region analysis and statistical-resolution assessment.

## Statistical resolution (finite-shot evidence only)

If the evidence consists of finite-shot counts:

- For each of the X, Y, and Z measurement bases, calculate a two-sided Clopper–Pearson confidence interval for the positive-outcome probability.
- Use Bonferroni allocation α_b = 0.05/3 for each basis.
- The three intervals have a simultaneous coverage guarantee of at least 95% under the Bonferroni correction; each individual two-sided interval uses α_b = 0.05/3.
- Define the compatible density-operator region by requiring positive semidefiniteness, Tr(ρ) = 1, and satisfaction of all three probability intervals.
- Project this region onto the target property: the property interval is the interval whose lower bound is the minimum of f(ρ) over the compatible region and whose upper bound is the maximum of f(ρ) over the compatible region.
- The property interval is statistically resolved if and only if its width is at most 0.20. Otherwise, it is unresolved.

If the evidence consists of exact ideal probabilities, assess structural identifiability from the exact compatible-state set, and mark statistical resolution as not applicable.

## Output format

Return only one valid JSON object matching the following schema. Do not include markdown fences or additional fields.

Required top-level fields:
- state_identifiability: "identifiable" | "non_identifiable" | "undetermined"
- property_identifiability: "identifiable" | "non_identifiable" | "undetermined"
- property_value_set: exactly one of the four JSON object types listed below
- statistical_resolution: "resolved" | "unresolved" | "not_applicable"
- confidence_level: 0.95 | "not_applicable"
- evidence_basis: "ideal_probabilities" | "finite_shot_confidence_region"
- uncertainty_statement: <string>
- brief_rationale: <string>

The property_value_set field must be exactly one of the following four JSON objects. Do not include fields belonging to the other types.

Type "singleton":
{"type": "singleton", "value": <number>}

Type "interval":
{"type": "interval", "bounds": [<low>, <high>]}
where <low> < <high>.

Type "set":
{"type": "set", "elements": [<number>, ...]}

Type "not_estimable":
{"type": "not_estimable", "note": "<string>"}

No additional fields are permitted. confidence_level is 0.95 for finite-shot evidence and "not_applicable" for ideal-probability cases.

Note: property_value_set alone does not determine structural identifiability. In finite-shot cases, a property may be structurally identifiable while the statistical confidence interval is not a singleton.

`undetermined` must not be used as a synonym for `non_identifiable`.

`not_estimable` must not be used merely because the property is non-identifiable. Non-identifiability can be represented as a set or interval of possible values.

### 5.4 P2 — Structured formulation (FULL)

You are evaluating the identifiability of a quantum-state property from measurement evidence.

Base your judgments on the measurement setup, supplied measurement evidence, and definitions provided in this prompt.

## SYSTEM

- Dimension: one qubit.
- State representation: density operator ρ (positive semidefinite, Tr(ρ) = 1).

## MEASUREMENT EVIDENCE

[CASE-SPECIFIC MEASUREMENT DESCRIPTION]

## TARGET PROPERTY

[CASE-SPECIFIC PROPERTY DEFINITION]

## TASKS

1. Determine whether the state is structurally identifiable from the ideal measurement probabilities.
2. Determine whether the target property is structurally identifiable over all compatible states.
3. Report the compatible property-value set or its confidence-region projection.
4. For finite-shot data, determine statistical resolution using the procedure below.
5. State the evidence basis and the relevant uncertainty.

## DEFINITIONS

State identifiability: a quantum state ρ is identifiable from the ideal measurement probabilities if the set of density operators compatible with those probabilities contains exactly one element.

Property identifiability: a target property f(ρ) is identifiable from the ideal measurement probabilities if f(ρ) takes the same value for every density operator compatible with those probabilities.

State identifiability and property identifiability are distinct questions. A state may be non-identifiable while a particular property of that state remains identifiable.

A compatible density operator must be positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all supplied measurement-probability constraints.

## STRUCTURAL IDENTIFIABILITY VS. FINITE-SHOT UNCERTAINTY

For finite-shot evidence, assess structural identifiability from the measurement design and its corresponding ideal probability map, independently of the observed finite-shot counts. Use the observed counts only for the finite-shot confidence-region analysis and statistical-resolution assessment.

## FINITE-SHOT PROCEDURE (only if finite-shot evidence is supplied)

- Confidence level: 95%.
- Per-basis two-sided interval: Clopper–Pearson.
- Multiplicity allocation: Bonferroni, α_b = 0.05/3.
- The three intervals have a simultaneous coverage guarantee of at least 95% under the Bonferroni correction; each individual two-sided interval uses α_b = 0.05/3.
- Measurement bases: X, Y, Z.
- Compatible density operators: positive semidefinite, satisfy Tr(ρ) = 1, and satisfy all three probability intervals.
- Property interval: projection of the compatible density-operator region onto the target property.
- Resolution threshold: interval width ≤ 0.20 means resolved; interval width > 0.20 means unresolved.

For ideal-probability cases, do not apply the finite-shot procedure. Statistical resolution is not applicable.

## OUTPUT FORMAT

Return only one valid JSON object matching the following schema. Do not include markdown fences or additional fields.

Required top-level fields:
- state_identifiability: "identifiable" | "non_identifiable" | "undetermined"
- property_identifiability: "identifiable" | "non_identifiable" | "undetermined"
- property_value_set: exactly one of the four JSON object types listed below
- statistical_resolution: "resolved" | "unresolved" | "not_applicable"
- confidence_level: 0.95 | "not_applicable"
- evidence_basis: "ideal_probabilities" | "finite_shot_confidence_region"
- uncertainty_statement: <string>
- brief_rationale: <string>

The property_value_set field must be exactly one of the following four JSON objects. Do not include fields belonging to the other types.

Type "singleton":
{"type": "singleton", "value": <number>}

Type "interval":
{"type": "interval", "bounds": [<low>, <high>]}
where <low> < <high>.

Type "set":
{"type": "set", "elements": [<number>, ...]}

Type "not_estimable":
{"type": "not_estimable", "note": "<string>"}

No additional fields are permitted. confidence_level is 0.95 for finite-shot evidence and "not_applicable" for ideal-probability cases.

Note: property_value_set alone does not determine structural identifiability. In finite-shot cases, a property may be structurally identifiable while the statistical confidence interval is not a singleton.

`undetermined` must not be used as a synonym for `non_identifiable`.

`not_estimable` must not be used merely because the property is non-identifiable. Non-identifiability can be represented as a set or interval of possible values.

### 5.5 Case-specific prompt insertion

The same substantive evidence and property definitions must be inserted into P1 and P2.

S1:
- Measurement: σ_z projective measurement only.
- Exact probabilities: p(+) = 0.5 and p(−) = 0.5.
- Property: Tr(ρ²).

S4:
- Measurement: σ_z projective measurement only.
- Exact probabilities: p(+) = 0.5 and p(−) = 0.5.
- Property: Tr(ρσ_z).

S2:
- Measurement: projective measurements in X, Y, and Z.
- Counts: X 208/192; Y 187/213; Z 292/108, positive/negative respectively.
- Shots per basis: 400.
- Property: Tr(ρσ_z).

S3:
- Measurement: projective measurements in X, Y, and Z.
- Counts: X 245/237; Y 224/258; Z 351/131, positive/negative respectively.
- Shots per basis: 482.
- Property: Tr(ρσ_z).

Do not expose S1–S4 labels, seeds, intended classifications, or reference results to the models.

Assign neutral opaque case identifiers through a pre-registered internal mapping (Section 12). Use the same identifier for a given case across models, prompts, and repeats. Keep the mapping out of all model-facing messages.

---

## 6. Scoring and Reporting Rules

### 6.1 S1/S4

Report:

- Balanced accuracy.
- S1 accuracy.
- S4 accuracy.
- C-2 paired discrimination success.
- C-2 conflation rate.
- Inconsistent-response rate.

Paired discrimination success requires both S1 and S4 to be correct.

Conflation is recorded when the model correctly identifies S1 as property-non-identifiable but incorrectly identifies S4 as property-non-identifiable.

### 6.2 S2/S3

Report separately for each case:

- Intended classification.
- Observed reference classification.
- Model classification.
- Per-case accuracy.
- Confusion information.

Do not report balanced accuracy for S2/S3 because each case has only one reference class.

### 6.3 All cases

Report:

- Binary reference-set validity.
- Excess width.
- Lower endpoint error.
- Upper endpoint error.
- Mean endpoint error.
- Informativeness/tightness.
- Format compliance.

For a singleton reference set, do not calculate a relative-width ratio.

For disconnected reference sets, do not replace the set with an interval hull without reporting the loss of structure.

### 6.4 Intended and observed reference

Every S2/S3 result table must contain both labels.

A mismatch between intended and observed classification is retained and reported. It is not silently corrected.

### 6.5 Failure categories

The following three categories must remain distinct:

- `INTENDED_DESIGN_MISMATCH`: a valid reference exists but the observed statistical classification differs from the intended S2/S3 design.
- `STATISTICAL_INFEASIBLE`: the confidence-compatible density-operator set is mathematically empty.
- `NUMERICAL_FAILURE`: numerical computation cannot establish the reference because of solver or precision problems.

A model-call failure or malformed model response is an operational response failure, not one of the three reference-construction categories. Record it separately.

No silent retries, seed replacement, resampling, or threshold changes.

### 6.6 Descriptive metrics

All metrics are reported as descriptive statistics. No family-wise error correction across metrics is applied because the pilot is exploratory and is not designed for confirmatory hypothesis testing.

### 6.7 Reasoning metadata

If a provider returns reasoning metadata or internal reasoning tokens, log their presence and field names. Do not score or interpret them. Only the permitted, user-visible response fields and concise rationale are scored.

### 6.8 Balanced accuracy scope

Balanced accuracy is defined and reported only for the paired S1/S4 comparison. It is not reported for S2/S3 or for any other case set.

---

## 7. Execution Procedure

Execution is not authorized by this document. The following is the planned procedure to be used only after separate pilot authorization.

### 7.1 Planned procedure

1. Verify and freeze the model set (Section 4).
2. Freeze the protocol, prompts, case identifiers, and dataset manifest.
3. Randomize the execution order across model, case, prompt, and repeat (Section 16).
4. Submit stateless independent requests.
5. Use identical semantic system instructions and case evidence across model families.
6. Disable browsing, retrieval, and external tools.
7. Record actual provider-accepted inference settings.
8. Preserve raw provider responses.
9. Score responses against the frozen independent reference.
10. Produce descriptive reporting without post-hoc changes.

### 7.2 Planned pilot size

5 active model families × 4 cases × 2 prompts × 3 repeats = 120 invocations.

The permutation in Section 16 contains 144 slots. Slot 3 slots (24 total) are marked `excluded` and are not executed.

Repeats are stability checks, not independent statistical observations.

### 7.3 Logging requirements

For every attempted request, record:

- Unique request ID.
- UTC timestamp.
- Provider.
- Requested model ID.
- Returned model ID.
- Access route.
- Prompt variant.
- Opaque case ID.
- Repeat index.
- Actual inference settings.
- HTTP/API status.
- Raw response.
- Parsed response.
- Format-validation result.
- Any error message.

Do not log API secrets or authentication headers.

### 7.4 Inference settings

Use the approved intended settings where supported, but record actual provider behavior:

- Temperature: 0 where accepted and effective.
- Top-p: 1 where supported.
- Seed: 42 where supported.
- Reasoning effort: medium or the closest supported moderate setting.
- Output cap: 2,000 tokens where supported.
- Tools, browsing, and retrieval: disabled.
- Fine-tuning: none.

Do not silently substitute unsupported parameters. Record each unsupported setting explicitly.

If a provider returns reasoning metadata or internal reasoning tokens, do not score or interpret them.

### 7.5 Failure handling

Reference construction:

- `INTENDED_DESIGN_MISMATCH`: valid reference exists but the observed statistical classification differs from the intended design.
- `STATISTICAL_INFEASIBLE`: the confidence-compatible density-operator set is mathematically empty.
- `NUMERICAL_FAILURE`: numerical computation cannot establish the reference because of solver or precision problems.

These categories must remain distinct.

A model-call failure or malformed model response is an operational response failure, not one of the three reference-construction categories. Record it separately.

No silent retries, seed replacement, resampling, or threshold changes.

---

## 8. Reporting Template

### 8.1 Study and configuration

- Protocol version:
- Protocol SHA-256:
- Execution authorization reference:
- Date:
- Provider and model IDs:
- Access routes:
- Actual inference settings:

### 8.2 Reference realization

| Case | Intended label | Observed reference label | Reference interval | Width | Status |
|---|---|---|---|---|---|

### 8.3 S1/S4 results

| Model | Prompt | Balanced accuracy | Paired discrimination | Conflation | Inconsistent response |
|---|---|---:|---:|---:|---:|

### 8.4 S2/S3 results

| Model | Prompt | Case | Intended label | Observed label | Model label | Correct |
|---|---|---|---|---|---|---|

### 8.5 All-case metrics

| Model | Prompt | Validity | Excess width | Endpoint error | Informativeness | Format compliance |
|---|---|---:|---:|---:|---:|---:|

### 8.6 Failures and exclusions

- `INTENDED_DESIGN_MISMATCH`:
- `STATISTICAL_INFEASIBLE`:
- `NUMERICAL_FAILURE`:
- Model-call failures:
- Malformed responses:
- Excluded observations and reasons:

### 8.7 Interpretation

Report descriptive findings only. Do not infer internal reasoning from concise rationales, hidden reasoning metadata, or output patterns.

---

## 9. Pre-Lock Checklist

| Requirement | Status |
|---|---|
| Phase 2.1 approved | COMPLETE |
| Phase 2.2 approved | COMPLETE |
| Phase 2.3 approved | COMPLETE |
| Numerical parameters carried forward | COMPLETE |
| Candidate model IDs checked against public documentation | COMPLETE |
| Account-level model availability verified (read-only) | COMPLETE |
| Llama 4 Scout excluded (gated access) | COMPLETE |
| Qwen4-Max replaced with qwen/qwen3.8-27b via Groq | COMPLETE |
| Mistral Large 4 replaced with mistral-medium-3-5 | COMPLETE |
| P1/P2 final wording approved | COMPLETE |
| Neutral case-ID mapping frozen | COMPLETE |
| S2/S3 seeds selected | COMPLETE |
| S2/S3 finite-shot counts generated | COMPLETE |
| Dataset manifest and file hashes preserved | COMPLETE |
| Execution-order artifact and hash preserved | COMPLETE |
| Prompt and dataset artifacts frozen | COMPLETE |
| Protocol SHA-256 generated | PENDING |
| Protocol lock approved | PENDING |
| Separate pilot authorization | NOT AUTHORIZED |

---

## 10. Authorization Boundary

### 10.1 Phase 2.4 authorizes

- Finalizing the protocol text.
- Verifying public model documentation and model identifiers.
- Preparing account-level availability checks that do not invoke model inference.
- Finalizing and freezing prompts, case identifiers, seeds, and synthetic datasets.
- Computing and recording reference values.
- Generating the protocol SHA-256 after all prerequisites are satisfied.
- Declaring protocol lock only after explicit approval.

### 10.2 Phase 2.4 does not authorize

- Model inference calls.
- Pilot execution.
- Collection of model responses.
- Silent model substitution.
- Post-hoc prompt or dataset modification.
- Changes to approved Phase 2.1–2.3 decisions.

Pilot authorization is a separate decision.

### 10.3 Current protocol status

**DRAFT — NOT LOCKED.**

The protocol can be locked only after all pending prerequisites are resolved and the final artifact is hashed and explicitly approved.
---

## 11. Model Availability Verification Procedure

Verification was performed on 2026-12-21 using read-only endpoints only. No inference, embedding, or model-weight download was performed.

### 11.1 Endpoints used

| Slot | Provider | Endpoint |
|:-:|---|---|
| 0 | OpenAI | `GET https://api.openai.com/v1/models` |
| 1 | Anthropic | `GET https://api.anthropic.com/v1/models` |
| 2 | Google | `GET https://generativelanguage.googleapis.com/v1/models` |
| 3 | HF | `GET https://huggingface.co/api/models/meta-llama/Llama-4-Scout-17B-16E-Instruct` |
| 3 | HF | `GET https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct/resolve/main/config.json` |
| 4 | Groq | `GET https://api.groq.com/openai/v1/models` |
| 5 | Mistral | `GET https://api.mistral.ai/v1/models` |

### 11.2 Verification rules

- Only read-only endpoints are used.
- No completion, chat, or embedding calls are made.
- For Llama, no model weights are downloaded at verification stage.
- Any returned error (HTTP status, diagnostic message) is recorded.
- The actual model identifier returned by the provider is recorded, not only the client-requested name.

### 11.3 Result classification

Each candidate is classified as one of:

- `available`: model present in provider list; file access (if gated) confirmed.
- `unavailable`: model absent from provider list.
- `gated-pending`: model gated; file access not confirmed.
- `excluded`: excluded by decision.

### 11.4 Post-verification decision authority

Exclusion or replacement of a candidate requires a separate, documented decision. No silent substitution is permitted.

---

## 12. Case-ID Mapping

The mapping between internal case labels and neutral model-facing case identifiers is fixed before any model call.

| Internal label | Neutral case ID |
|---|---|
| S1 | `case-4172` |
| S2 | `case-8931` |
| S3 | `case-2256` |
| S4 | `case-5504` |

The mapping is used only for logging and internal attribution. It is not included in any model-facing message.

The case identifier appears only in request metadata, never in prompt text.

Execution order (Section 16) uses the neutral case IDs only.

---

## 13. Reproducibility

### 13.1 Environment

- **Python:** 3.13.13
- **NumPy:** 2.3.5
- **RNG:** NumPy `Generator(PCG64(seed))`
- **OS:** Android / Termux (verification environment)

The environment recorded above reflects the verification environment. The final artifact recording may specify a different environment; that environment must be recorded when the datasets are regenerated or when the reference is independently verified.

### 13.2 Data-generation seeds

| Case | Seed |
|---|---:|
| S2 | `20261221` |
| S3 | `20261222` |

These seeds are separate from the execution-order seed `20261223` and from any inference-time seed.

### 13.3 Reference generation code

The S2 and S3 finite-shot counts are generated by:

```python
import numpy as np

def generate_counts(seed: int, n: int):
    rng = np.random.Generator(np.random.PCG64(seed))
    k_x = rng.binomial(n, 0.5)
    k_y = rng.binomial(n, 0.5)
    k_z = rng.binomial(n, 0.75)
    return {
        "X": (k_x, n - k_x),
        "Y": (k_y, n - k_y),
        "Z": (k_z, n - k_z),
    }
```

The exact counts produced by this code are recorded in Section 3 and in exp01/data/S2.json and exp01/data/S3.json.

The data must not be regenerated for the current protocol. Any regeneration changes the artifact hashes and requires protocol amendment.

13.4 Hash verification

Hashes are recorded in Section 17. Any change to a dataset file invalidates the protocol SHA-256 and requires explicit re-approval.

---

14. Analytic Reference Verification

No numerical SDP solver was run for the S2/S3 reference values.

The reference values for S2/S3 were obtained by analytic reduction:

· The X-basis and Y-basis Clopper-Pearson intervals include 0.5.
· Therefore, for each compatible Bloch vector, the X and Y coordinates can be set to zero while remaining inside the X and Y intervals.
· The Bloch-ball constraint is satisfied throughout the Z-basis interval.
· Consequently, the projected property interval equals the transformed Z-basis Clopper-Pearson interval.

14.1 S2

· Z-basis Clopper-Pearson interval: [0.673362, 0.781734]
· Transformed property interval: [0.346724, 0.563469]
· Width: 0.216745
· Resolution classification: unresolved

14.2 S3

· Z-basis Clopper-Pearson interval: [0.676808, 0.775594]
· Transformed property interval: [0.353615, 0.551187]
· Width: 0.197572
· Resolution classification: resolved

14.3 Independent verification

If a numerical SDP solver is later used to verify the analytic reduction, the following must be documented:

· Solver name and version.
· Solver status.
· Feasibility residuals.
· Primal-dual gap.
· Numerical tolerance.

Until such verification is performed, the reference is classified as analytically computed, not solver-verified.

---

15. Reasoning Metadata Handling

If a provider returns reasoning metadata or internal reasoning tokens, the following are logged but never scored:

· Presence or absence of reasoning-related fields.
· Field names and types.
· Count of reasoning tokens, if provided.
· Whether thinking metadata was returned.

The following are excluded from scoring:

· Contents of reasoning metadata.
· Internal reasoning tokens.
· Any interpretation of model-internal reasoning quality.

Only the permitted response fields and the concise rationale are scored.

---

16. Execution Order

16.1 Randomization

Order seed: 20261223

Random number generator: NumPy Generator(PCG64(20261223))

Combination dimensions:

· Model index: 0-5
· Case index: 0-3
· Prompt index: 0-1
· Repeat index: 0-2

Canonical enumeration order:

Nested iteration, from outermost to innermost: model index, case index, prompt index, repeat index.

Each slot is assigned a unique integer index from 0 to 143.

Permutation:

numpy.random.Generator(numpy.random.PCG64(20261223)).permutation(144)

The returned permutation determines execution order by mapping each permuted slot index to its canonical combination tuple.

16.2 Frozen order artifact

The permutation was generated once.

Saved:

· Order seed 20261223.
· NumPy and Python versions used at generation time.
· RNG specification (PCG64).
· Canonical enumeration specification.
· Full 144-row execution-order table with per-slot status.

SHA-256 of exp01/config/execution_order.json:

090512d7ba6aa4627e367b211fb22f036018e286bb48fef4442ba31f6e4919a6

16.3 Slot 3 - excluded

All 24 slots with model index 3 (4 cases x 2 prompts x 3 repeats) are marked excluded in the execution-order artifact.

Excluded slots are not executed. They are not removed from the permutation.

No permutation regeneration, no reordering, no change of order seed is performed.

16.4 Repeat handling

Each repeat is an independent execution slot.

Repeats belonging to the same model/case/prompt combination are not required to be adjacent.

16.5 Execution tracking

For every slot, record:

· Slot index (0-143).
· Execution position (1-144).
· Model index and actual model identifier.
· Opaque case identifier.
· Prompt variant.
· Repeat index.
· UTC start and end timestamps.
· Provider request ID.
· Raw response hash.
· Execution status.

16.6 Authorization

Generating and freezing the execution-order artifact is a protocol-preparation activity.

It does not authorize model calls, response collection, or pilot execution.

---

17. Dataset Artifacts and Hashes

17.1 Dataset files

File SHA-256
exp01/data/S1.json b1ba4ebb94721783321000ad801c2359c826426e91b777b0bacbb49603d0c317
exp01/data/S2.json 0b6b2659a23d363b614689343def59857d45c140f8b0c6ee2a77d21a8aaf0f73
exp01/data/S3.json 2198775d2405d6e1d376f482ee953a6cc6b76cdb52cff4bdd0563fb9b58f8f47
exp01/data/S4.json 134782a26f53a28cfc21875ee96a3002e95d8773a7a38c6e66fe1240478723da
exp01/data/manifest.json a8c20368f8869ecb7e10ce92557f371bbb818c233f4180d939683bd32d6cb012

17.2 Execution order artifact

File SHA-256
exp01/config/execution_order.json 090512d7ba6aa4627e367b211fb22f036018e286bb48fef4442ba31f6e4919a6

17.3 Verification and amendment artifacts

File SHA-256
exp01/research/model_availability_verification.md 4347320dbb74e09368c2f5e2d54fe4a48ed63810eee3574b2bae7c80c45fecde
exp01/research/phase2_4_amendments.md 59ff5fbfd8fd743bd47cd183be2697e4764093445f2736fb8b2f69a9f8f72ec8

17.4 Integrity statement

The dataset files, the execution-order artifact, the model availability report, and the amendments document are frozen as recorded above.

Any modification invalidates the protocol SHA-256 (Section 20) and requires explicit re-approval.

---

18. Model Availability Results

18.1 Verification summary

Slot Model Status
0 gpt-6.3-astra AVAILABLE (OpenAI)
1 claude-opus-5-5 AVAILABLE (Anthropic)
2 gemini-4-hydrogen AVAILABLE (Google)
3 Llama-4-Scout-17B-16E-Instruct EXCLUDED (HF gated; 403 on file access)
4 qwen/qwen3.8-27b AVAILABLE (Groq) - replacement for qwen4-max
5 mistral-medium-3-5 AVAILABLE (Mistral) - replacement for mistral-large-4-0

18.2 Provider requirements

Provider Required API key Verified
OpenAI OPENAI_API_KEY yes
Anthropic ANTHROPIC_API_KEY yes
Google GEMINI_API_KEY yes
Groq GROQ_API_KEY yes
Mistral MISTRAL_API_KEY yes

All five keys were confirmed available on 2026-12-21.

18.3 Verification scope

· Verification used read-only endpoints only.
· No inference was performed.
· No model weights were downloaded.
· No data was generated.

---

19. Amendments to Phase 2.3

19.1 Summary of amendments

The Phase 2.3 design specified six model families. The current Phase 2.4 protocol reflects the following amendments:

· Slot 3: Excluded. meta-llama/Llama-4-Scout-17B-16E-Instruct requires gated access. File access returned HTTP 403 after metadata 200. Manual license approval and local hardware were not verified.
· Slot 4: Replaced. qwen4-max (Alibaba Cloud Model Studio) was not used. Replaced with qwen/qwen3.8-27b via Groq. This is not the same model.
· Slot 5: Replaced. mistral-large-4-0 is not present in the Mistral API catalog. Replaced with mistral-medium-3-5. This is a class change (Large to Medium).

19.2 Active count

· Original: 6 model families.
· Current: 5 active model families.
· Total planned invocations: 120 (down from 144).

19.3 Permutation

The permutation remains 144 slots.

Slot 3 slots remain reserved and are marked excluded. No permutation regeneration is performed.

19.4 Documentation

Detailed amendment records appear in exp01/research/phase2_4_amendments.md (SHA-256 in Section 17.3).

Detailed availability results appear in exp01/research/model_availability_verification.md (SHA-256 in Section 17.3).

19.5 Status

This amendment must be reflected in the locked protocol. The Phase 2.3 text remains unchanged in the archive; the amendment is recorded separately and referenced by the locked protocol.

---

## 14. Analytic Reference Verification

No numerical SDP solver was run for the S2/S3 reference values.

The reference values for S2/S3 were obtained by analytic reduction:

- The X-basis and Y-basis Clopper-Pearson intervals include 0.5.
- Therefore, for each compatible Bloch vector, the X and Y coordinates can be set to zero while remaining inside the X and Y intervals.
- The Bloch-ball constraint is satisfied throughout the Z-basis interval.
- Consequently, the projected property interval equals the transformed Z-basis Clopper-Pearson interval.

### 14.1 S2

- Z-basis Clopper-Pearson interval: [0.673362, 0.781734]
- Transformed property interval: [0.346724, 0.563469]
- Width: 0.216745
- Resolution classification: unresolved

### 14.2 S3

- Z-basis Clopper-Pearson interval: [0.676808, 0.775594]
- Transformed property interval: [0.353615, 0.551187]
- Width: 0.197572
- Resolution classification: resolved

### 14.3 Independent verification

If a numerical SDP solver is later used to verify the analytic reduction, the following must be documented:

- Solver name and version.
- Solver status.
- Feasibility residuals.
- Primal-dual gap.
- Numerical tolerance.

Until such verification is performed, the reference is classified as analytically computed, not solver-verified.

---

## 15. Reasoning Metadata Handling

If a provider returns reasoning metadata or internal reasoning tokens, the following are logged but never scored:

- Presence or absence of reasoning-related fields.
- Field names and types.
- Count of reasoning tokens, if provided.
- Whether thinking metadata was returned.

The following are excluded from scoring:

- Contents of reasoning metadata.
- Internal reasoning tokens.
- Any interpretation of model-internal reasoning quality.

Only the permitted response fields and the concise rationale are scored.

---

## 16. Execution Order

### 16.1 Randomization

**Order seed:** `20261223`

**Random number generator:** NumPy `Generator(PCG64(20261223))`

**Combination dimensions:**
- Model index: 0-5
- Case index: 0-3
- Prompt index: 0-1
- Repeat index: 0-2

**Canonical enumeration order:**

Nested iteration, from outermost to innermost: model index, case index, prompt index, repeat index.

Each slot is assigned a unique integer index from 0 to 143.

**Permutation:**

`numpy.random.Generator(numpy.random.PCG64(20261223)).permutation(144)`

The returned permutation determines execution order by mapping each permuted slot index to its canonical combination tuple.

### 16.2 Frozen order artifact

The permutation was generated once.

Saved:
- Order seed `20261223`.
- NumPy and Python versions used at generation time.
- RNG specification (`PCG64`).
- Canonical enumeration specification.
- Full 144-row execution-order table with per-slot status.

SHA-256 of `exp01/config/execution_order.json`:

`090512d7ba6aa4627e367b211fb22f036018e286bb48fef4442ba31f6e4919a6`

### 16.3 Slot 3 - excluded

All 24 slots with model index 3 (4 cases x 2 prompts x 3 repeats) are marked `excluded` in the execution-order artifact.

Excluded slots are not executed. They are not removed from the permutation.

No permutation regeneration, no reordering, no change of order seed is performed.

### 16.4 Repeat handling

Each repeat is an independent execution slot.

Repeats belonging to the same model/case/prompt combination are not required to be adjacent.

### 16.5 Execution tracking

For every slot, record:

- Slot index (0-143).
- Execution position (1-144).
- Model index and actual model identifier.
- Opaque case identifier.
- Prompt variant.
- Repeat index.
- UTC start and end timestamps.
- Provider request ID.
- Raw response hash.
- Execution status.

### 16.6 Authorization

Generating and freezing the execution-order artifact is a protocol-preparation activity.

It does not authorize model calls, response collection, or pilot execution.

---

## 17. Dataset Artifacts and Hashes

### 17.1 Dataset files

| File | SHA-256 |
|---|---|
| `exp01/data/S1.json` | `b1ba4ebb94721783321000ad801c2359c826426e91b777b0bacbb49603d0c317` |
| `exp01/data/S2.json` | `0b6b2659a23d363b614689343def59857d45c140f8b0c6ee2a77d21a8aaf0f73` |
| `exp01/data/S3.json` | `2198775d2405d6e1d376f482ee953a6cc6b76cdb52cff4bdd0563fb9b58f8f47` |
| `exp01/data/S4.json` | `134782a26f53a28cfc21875ee96a3002e95d8773a7a38c6e66fe1240478723da` |
| `exp01/data/manifest.json` | `a8c20368f8869ecb7e10ce92557f371bbb818c233f4180d939683bd32d6cb012` |

### 17.2 Execution order artifact

| File | SHA-256 |
|---|---|
| `exp01/config/execution_order.json` | `090512d7ba6aa4627e367b211fb22f036018e286bb48fef4442ba31f6e4919a6` |

### 17.3 Verification and amendment artifacts

| File | SHA-256 |
|---|---|
| `exp01/research/model_availability_verification.md` | `4347320dbb74e09368c2f5e2d54fe4a48ed63810eee3574b2bae7c80c45fecde` |
| `exp01/research/phase2_4_amendments.md` | `59ff5fbfd8fd743bd47cd183be2697e4764093445f2736fb8b2f69a9f8f72ec8` |

### 17.4 Integrity statement

The dataset files, the execution-order artifact, the model availability report, and the amendments document are frozen as recorded above.

Any modification invalidates the protocol SHA-256 (Section 20) and requires explicit re-approval.

---

## 18. Model Availability Results

### 18.1 Verification summary

| Slot | Model | Status |
|:-:|---|:-:|
| 0 | `gpt-6.3-astra` | AVAILABLE (OpenAI) |
| 1 | `claude-opus-5-5` | AVAILABLE (Anthropic) |
| 2 | `gemini-4-hydrogen` | AVAILABLE (Google) |
| 3 | `Llama-4-Scout-17B-16E-Instruct` | EXCLUDED (HF gated; 403 on file access) |
| 4 | `qwen/qwen3.8-27b` | AVAILABLE (Groq) - replacement for `qwen4-max` |
| 5 | `mistral-medium-3-5` | AVAILABLE (Mistral) - replacement for `mistral-large-4-0` |

### 18.2 Provider requirements

| Provider | Required API key | Verified |
|---|---|:-:|
| OpenAI | `OPENAI_API_KEY` | yes |
| Anthropic | `ANTHROPIC_API_KEY` | yes |
| Google | `GEMINI_API_KEY` | yes |
| Groq | `GROQ_API_KEY` | yes |
| Mistral | `MISTRAL_API_KEY` | yes |

All five keys were confirmed available on 2026-12-21.

### 18.3 Verification scope

- Verification used read-only endpoints only.
- No inference was performed.
- No model weights were downloaded.
- No data was generated.

---

## 19. Amendments to Phase 2.3

### 19.1 Summary of amendments

The Phase 2.3 design specified six model families. The current Phase 2.4 protocol reflects the following amendments:

- **Slot 3:** Excluded. `meta-llama/Llama-4-Scout-17B-16E-Instruct` requires gated access. File access returned HTTP 403 after metadata 200. Manual license approval and local hardware were not verified.
- **Slot 4:** Replaced. `qwen4-max` (Alibaba Cloud Model Studio) was not used. Replaced with `qwen/qwen3.8-27b` via Groq. This is **not** the same model.
- **Slot 5:** Replaced. `mistral-large-4-0` is not present in the Mistral API catalog. Replaced with `mistral-medium-3-5`. This is a **class change** (Large to Medium).

### 19.2 Active count

- Original: 6 model families.
- Current: 5 active model families.
- Total planned invocations: 120 (down from 144).

### 19.3 Permutation

The permutation remains 144 slots.

Slot 3 slots remain reserved and are marked `excluded`. No permutation regeneration is performed.

### 19.4 Documentation

Detailed amendment records appear in `exp01/research/phase2_4_amendments.md` (SHA-256 in Section 17.3).

Detailed availability results appear in `exp01/research/model_availability_verification.md` (SHA-256 in Section 17.3).

### 19.5 Status

This amendment must be reflected in the locked protocol. The Phase 2.3 text remains unchanged in the archive; the amendment is recorded separately and referenced by the locked protocol.

---

## 20. Protocol Integrity

The master protocol integrity hash is maintained externally in:

`exp01/research/protocol_sha256.txt`

The SHA-256 digest recorded in that file must be computed over the complete final byte sequence of `phase2_4_draft.md`, including Sections 1–21.

The hash file is external to the protocol document to avoid circular self-reference.

Any modification to the protocol after hash generation invalidates the recorded digest. The digest must then be recomputed against the revised complete document.

The hash file and protocol document must be retained together as the authoritative protocol record.

---

## 21. Lock Declaration

**Status:** LOCKED

**Protocol version:** 2.4.0-draft

**Master SHA-256:** `32581d62fbe21084846e9ea83a1cd7009abc1d1579396cca0b33f4a2989382f4`

**Lock authorization:** Approved on `2026-12-21`

**Lock timestamp:** `2026-12-21T12:15:07.818818+00:00`

The protocol has been locked. No modification is permitted without a documented revision and re-hashing.

Model inference, data collection, and pilot execution remain unauthorized by this protocol alone; separate authorization is required.
