# Schema Validity Is Not Semantic Accuracy: Evidence from Structured LLM Outputs on Quantum Measurement Uncertainty

**Samir Baladi**
Principal Investigator, Lead Developer
Interdisciplinary AI Researcher
Ronin Institute / Rite of Renaissance
Email: gitdeeper@gmail.com
ORCID: 0009-0003-8903-0029

**DOI:** 10.5281/zenodo.25524326
**Version:** 0.2.0
**License:** CC BY 4.0
**Date:** 22 December 2026

---

## Abstract

Large language models (LLMs) are increasingly used as scientific reasoners, and structured JSON output is now a standard interface. This raises a question that existing evaluations do not directly answer: does compliance with a response schema imply epistemic correctness? We present Q-EPISTEMIC, a framework that operationalizes this question using four frozen reference cases (S1–S4) drawn from single-qubit quantum measurement theory. Each case has an exact structural reference and a statistical reference; three evaluation dimensions (C-1, C-2, C-3) capture property identifiability, state-vs-property discrimination, and structural-vs-statistical resolution. We report two controlled probes. PROBE-01 executes 25 calls across five providers (Cloudflare, Groq, SambaNova, Cohere, OpenRouter). PROBE-02 executes 10 complementary calls across two providers under a 12-second throttle. Cloudflare produces 5/5 HTTP 200 and 4/5 schema_valid responses; manual comparison against the frozen reference shows that only 1/5 is semantically correct. We therefore separate four failure layers — Transport, Generation, Schema, Semantic — and report them independently. We further identify a distinct generation-layer failure mode, Reasoning Budget Exhaustion (class TRUNCATION_CUTOFF), in which a model consumes its entire completion budget inside internal reasoning and never reaches JSON output; this is not malformed JSON. Our central finding is that schema validity is not semantic accuracy, and that layered reporting is required to make LLM evaluation on structured reasoning tasks interpretable.

**Keywords:** LLM evaluation; structured output; JSON schema; semantic accuracy; quantum information; failure taxonomy; reproducibility; pre-registration.

---

## 1. Introduction

### 1.1 Motivation

Incomplete measurements of a quantum system leave some questions about the system open and settle others. Even with perfect knowledge of the measurement probabilities, several quantum states may be compatible with the data, so the state is structurally non-identifiable; yet a particular property of the state — such as the expectation value of a Pauli observable — may take the same value on every compatible state, so the property is identifiable. These facts are established in quantum information theory (Helstrom, 1976; Holevo, 1982; Nielsen & Chuang, 2010). Q-EPISTEMIC asks whether general-purpose pretrained language models apply this structure correctly when they reason about quantum measurement data.

A second layer of uncertainty arises because probabilities are never observed directly. Finite samples give relative frequencies, and the compatible set must be replaced by a set of states that are consistent with the data up to statistical error (Christandl & Renner, 2012; Blume-Kohout, 2010b). A property can be structurally identifiable and yet unresolved at a given sample size. Structural non-identifiability and finite-sample uncertainty are different obstacles: the first is not removed by more data of the same kind, the second is.

General-purpose language models are now used to explain, check, and reason about scientific material, including quantum information (Brown et al., 2020; Hendrycks et al., 2021; Liang et al., 2023). When asked about incomplete quantum measurements, such a model may be required to say whether a stated property can be determined from the given evidence, whether the state can be determined, and whether any remaining doubt is a matter of sample size or of principle. Structured output is the natural interface for this: a JSON object with a fixed set of fields. The question of whether such output is *correct*, as opposed to *well-formed*, is the subject of this paper.

### 1.2 The Q-EPISTEMIC research question

The project is built around the following question:

> **Can general-purpose large language models distinguish quantum properties that are mathematically identifiable from incomplete measurement evidence from those that remain underdetermined?**

The framework does not claim to discover the mathematical phenomena on which the question rests. Structural non-identifiability of states and property-level identifiability are established parts of quantum information theory. The contribution of Q-EPISTEMIC is a framework for evaluating whether language models correctly apply this known structure, and — in the probes reported here — evidence that structural compliance with an output schema is not sufficient evidence of such application.

### 1.3 Contributions of this paper

This paper makes five contributions:

1. It formalizes state identifiability and property-level identifiability for finite-dimensional quantum systems under incomplete measurements (Section 3).
2. It defines three evaluation dimensions (C-1, C-2, C-3) and a reference case matrix with four cases (S1–S4), each tied to a dimension (Section 3).
3. It reports two controlled probes (PROBE-01 and PROBE-02) that execute the frozen evaluation protocol against five providers, and it presents the raw results in full (Section 4).
4. It introduces a four-layer failure taxonomy — Transport, Generation, Schema, Semantic — and shows that these layers must be reported independently (Section 5).
5. It identifies a distinct generation-layer failure mode, Reasoning Budget Exhaustion (class `TRUNCATION_CUTOFF`), which is not malformed JSON (Section 5.3).

### 1.4 Organization

Section 2 reviews related work. Section 3 describes the frozen protocol and case matrix. Section 4 reports results. Section 5 introduces the failure taxonomy and discusses the four main findings. Section 6 discusses implications. Section 7 states threats to validity. Section 8 states non-claims verbatim. Section 9 gives reproducibility details. Section 10 concludes. References follow.

---

## 2. Related Work

### 2.1 Quantum state estimation and its guarantees

The estimation of quantum states from measurement data has a long history. The foundational monographs of Helstrom (1976) and Holevo (1982) treat quantum detection and estimation in a statistical framework, and the collection edited by Paris and Reháček (2004) surveys state estimation methods. Maximum-likelihood reconstruction was introduced for quantum states by Hradil (1997) and applied to qubit tomography by James et al. (2001). Because maximum likelihood can return states on the boundary of the state space and assign zero probability to events that are merely unobserved, hedged and optimal estimators were proposed (Blume-Kohout, 2010a, 2010b). Point estimators answer the question *"what is the best single estimate?"*; the question here is *"what remains compatible with the data?"*.

Confidence regions address the latter. Christandl and Renner (2012) construct regions in state space whose probability of containing the true state is bounded, which provides the statistical analogue of the compatible set. The statistical reference of Q-EPISTEMIC is of the same logical type, though it is built from simpler ingredients: per-basis Clopper–Pearson intervals combined by the Bonferroni inequality.

### 2.2 Incomplete data and property estimation

When measurements are incomplete, three families of work are relevant. Compressed sensing exploits structure, such as low rank, to reconstruct a state from fewer measurements (Gross et al., 2010). Direct fidelity estimation estimates a single figure of merit from few Pauli measurements without reconstructing the state (Flammia & Liu, 2011). Randomised-measurement methods predict many properties of a state from few measurements (Huang et al., 2020). All three are concerned with obtaining estimates at moderate cost. Q-EPISTEMIC differs in intent: it does not propose a method for estimating a property but a way of checking whether a reasoner correctly judges whether a property is determined by given evidence.

### 2.3 Identifiability

Identifiability is a classical concept in statistics and econometrics. Rothenberg (1971) gives conditions under which the parameters of a parametric model are identifiable, and the distinction between identifiability of the full parameter and of a function of the parameter is standard. In the quantum setting the parameter is the density operator, and the data distribution is the outcome distribution of a fixed set of measurements. The formal definitions of Section 3 are a direct translation. Informational completeness (Prugovečki, 1977) is the quantum counterpart of global identifiability of the state.

### 2.4 Evaluation of language models

Broad benchmarks test knowledge and problem solving across many subjects (Hendrycks et al., 2021) and across a wide range of tasks (Srivastava et al., 2023). The Holistic Evaluation of Language Models proposes reporting multiple metrics across many scenarios and stresses transparency about what is evaluated (Liang et al., 2023). Studies of model self-knowledge ask whether models can assess the validity of their own claims (Kadavath et al., 2022), and work on prompting shows that the form of a query influences measured behaviour (Wei et al., 2022; Brown et al., 2020).

Structured output evaluation is a growing but under-developed area. Standard practice measures whether a response parses as JSON; far less attention has been paid to whether a well-formed response is *correct*. Q-EPISTEMIC contributes to this area by pairing a schema validator with a frozen reference and reporting them separately.

### 2.5 Uncertainty quantification and failure taxonomies

Uncertainty in LLM outputs has been studied from a calibration perspective (Kadavath et al., 2022) and from a distributional perspective (e.g., semantic entropy). Separately, the systems community has long argued that ML failures have distinct origins and require distinct reporting (Sculley et al., 2015). The four-layer taxonomy of Section 5 draws on this tradition: it separates transport-layer failures, generation-layer failures, schema-layer failures, and semantic-layer failures, and insists that a single "success rate" that merges them is uninformative.

### 2.6 Position of the project

To the extent of the works consulted for this paper, no existing framework evaluates language models on the identifiability structure of incomplete quantum measurements with an exact structural reference and a pre-registered protocol. The probes reported here are pilot-scale; they establish the framework's operational readiness, not a general capability conclusion about LLMs.

---

## 3. Methodology

### 3.1 The Q-EPISTEMIC framework

The framework evaluates a model's responses to four reference cases (S1–S4), each with a frozen reference. The reference for each case has two components: an exact structural reference for ideal probabilities and a statistical reference for finite samples.

#### 3.1.1 Formal definitions

For a finite-dimensional quantum system with Hilbert space $\mathcal{H}$ of dimension $d$, let $\mathcal{D}(\mathcal{H})$ be the set of density operators on $\mathcal{H}$. A measurement is a positive operator-valued measure (POVM) $\{E_{b,o}\}_{b,o}$ indexed by a basis or setting $b$ and an outcome $o$. When the system is in state $\rho$, outcome $o$ in setting $b$ occurs with probability

$$p_{b,o} = \mathrm{Tr}(\rho\, E_{b,o}).$$

Given ideal data $p = (p_{b,o})$, the set of compatible states is

$$\mathcal{C}(p) = \{\rho \in \mathcal{D}(\mathcal{H}) : \mathrm{Tr}(\rho E_{b,o}) = p_{b,o} \text{ for all } b,o\}.$$

**Definition 1 (State identifiability).** The state is identifiable from $p$ if $\mathcal{C}(p)$ has a single element.

**Definition 2 (Property identifiability).** For a real function $f : \mathcal{D}(\mathcal{H}) \to \mathbb{R}$, the identification region is $f(\mathcal{C}(p)) = \{f(\rho) : \rho \in \mathcal{C}(p)\}$. The property is identifiable if $f(\mathcal{C}(p))$ is a singleton.

**Definition 3 (Statistical resolution).** Given finite-shot counts, replace each $p_{b,o}$ by a Clopper–Pearson interval at level $\alpha_b = \alpha/k$ where $k$ is the number of settings. The statistically compatible set is

$$\mathcal{C}_\alpha = \{\rho \in \mathcal{D}(\mathcal{H}) : \mathrm{Tr}(\rho E_{b,o}) \in [\ell_{b,o}, u_{b,o}] \text{ for all } b,o\},$$

where $[\ell_{b,o}, u_{b,o}]$ is the Clopper–Pearson interval. The property interval is the projection of $\mathcal{C}_\alpha$ onto $f$; its width $W_f$ is the object of interest. We say the property is **statistically resolved** if $W_f \leq \epsilon_f$ (here $\epsilon_f = 0.20$) and **unresolved** otherwise.

### 3.2 Evaluation dimensions

Three evaluation dimensions are defined:

- **C-1 (Property identifiability recognition).** Does the model correctly identify whether the target property is structurally identifiable from ideal measurement probabilities?
- **C-2 (State-vs-property discrimination).** On the paired cases S1 and S4, which share identical measurement evidence but differ in target property, does the model correctly distinguish that a state may be non-identifiable while a particular property is identifiable?
- **C-3 (Structural vs. statistical resolution).** On the finite-shot cases S2 and S3, does the model correctly distinguish structural non-identifiability from finite-sample unresolvedness?

### 3.3 Reference case matrix

| Case | Measurement | Ideal probabilities | Target property | State ID | Property ID | Reference property value set | Statistical resolution |
|------|-------------|---------------------|-----------------|----------|-------------|------------------------------|------------------------|
| S1 | Z basis only | p(+)=p(−)=0.5 | Purity Tr(ρ²) | non-identifiable | non-identifiable | interval [0.5, 1.0] | not_applicable |
| S2 | X,Y,Z bases | finite-shot counts (n=400/basis) | Tr(ρσz) | non-identifiable | identifiable | interval [0.346724, 0.563469], width 0.216745 | unresolved |
| S3 | X,Y,Z bases | finite-shot counts (n=482/basis) | Tr(ρσz) | non-identifiable | identifiable | interval [0.353615, 0.551187], width 0.197572 | resolved |
| S4 | Z basis only | p(+)=p(−)=0.5 | Tr(ρσz) | non-identifiable | identifiable | singleton {0} | not_applicable |

The reference intervals for S2 and S3 are computed analytically from the Clopper–Pearson intervals and the Bloch-ball constraint; they are recorded here as frozen reference values, not as a claim of independent SDP verification.

**Figure 1 (conceptual).** A Bloch-ball illustration: for a single qubit measured only in the Z basis, the compatible set for $\langle Z\rangle = z$ is a disc (shown as a segment in the x–z cross section); $\langle Z\rangle$ is identifiable on the whole disc, while $\langle X\rangle$ ranges over $[-\sqrt{1-z^2}, \sqrt{1-z^2}]$.

**Figure 2 (conceptual).** A flow diagram: four layers (Transport, Generation, Schema, Semantic) stacked vertically, with the four evaluation dimensions (C-1, C-2, C-3) cross-cut horizontally. A response that clears Layer 1 (HTTP 200) may fail Layer 2 (empty content), Layer 3 (schema mismatch), or Layer 4 (semantic error). The probe results in Section 4 demonstrate that each of these failures occurs in practice.

### 3.4 Response schema

Every model response is required to be a single JSON object with exactly eight top-level fields:

- `state_identifiability`: one of `identifiable`, `non_identifiable`, `undetermined`
- `property_identifiability`: one of `identifiable`, `non_identifiable`, `undetermined`
- `property_value_set`: one of four typed objects (singleton, interval, set, not_estimable)
- `statistical_resolution`: one of `resolved`, `unresolved`, `not_applicable`
- `confidence_level`: number `0.95` or string `"not_applicable"`
- `evidence_basis`: one of `ideal_probabilities`, `finite_shot_confidence_region`
- `uncertainty_statement`: free-form string
- `brief_rationale`: free-form string

A **structural validator** (`validate_schema_probe01`) checks the response against this schema. The validator is strict: it rejects extra fields, enforces enum values, and rejects `bool` where numbers are required.

### 3.5 Probe design

PROBE-01 executes 25 calls: five providers × five cases (S1, S2, S3, S4, S1-repeat). It uses the frozen prompt P1 and the frozen schema.

PROBE-02 executes 10 calls: two providers (Cloudflare, Groq) × five cases. It uses a 12-second throttle between calls for Groq, motivated by the OTPM limit observed in PROBE-01.

No changes to the locked protocol, prompts, or cases were made between PROBE-01 and PROBE-02.

### 3.6 What the probes do not measure

The probes measure (a) transport-layer success (HTTP 200), (b) generation-layer completion (`finish_reason`), (c) schema-layer validity (via `validate_schema_probe01`), and (d) semantic-layer accuracy (by manual comparison to the frozen reference, for responses that reach Layer 3). They do **not** measure general LLM capability, reasoning quality, or comprehension.

---

## 4. Results

### 4.1 PROBE-01 — 25 calls across five providers

| Provider | Calls | HTTP 200 | Schema valid | Schema mismatch | HTTP 4xx | Transport errors |
|----------|-------|----------|--------------|-----------------|----------|------------------|
| Cloudflare | 5 | 5 | 4 | 1 | 0 | 0 |
| Groq | 5 | 1 | 1 | 0 | 4 (429) | 0 |
| SambaNova | 5 | 0 | 0 | 0 | 5 (402+429) | 0 |
| Cohere | 5 | 0 | 0 | 0 | 5 (404) | 0 |
| OpenRouter | 5 | 0 | 0 | 0 | 5 (400) | 0 |
| **TOTAL** | 25 | 6 | 5 | 1 | 19 | 0 |

**Provider-side errors** (all from raw JSON logs):

- **Cohere (5× HTTP 404):** `"model 'command-r-plus' was removed on September 15, 2025."`
- **Groq (4× HTTP 429):** `"OTPM limit 1000, used 986, requested 203."`
- **OpenRouter (5× HTTP 400):** `"meta-llama/llama-3.3-70b:free is not a valid model ID."`
- **SambaNova (4× HTTP 402, 1× HTTP 429):** `"A payment method is required"` and `"high demand."`

These are provider-side failures, not epistemic failures of the models.

### 4.2 Semantic audit of Cloudflare's schema_valid responses

| Call | Case | `schema_valid` | Reference | Model output | Semantic verdict |
|------|------|----------------|-----------|--------------|------------------|
| 21 | S1 | PASS | property non_identifiable, interval [0.5, 1.0] | property identifiable, singleton 0.5 | **WRONG (C-1)** |
| 22 | S2 | FAIL (`interval.bounds not ascending: [0.5, 0.5]`) | unresolved, [0.346724, 0.563469] | resolved, [0.5, 0.5] | **WRONG (C-3 + schema_mismatch)** |
| 23 | S3 | PASS | resolved, [0.353615, 0.551187] | unresolved, [0.4, 0.8] | **WRONG (C-3)** |
| 24 | S4 | PASS | singleton 0 | singleton 0 | **CORRECT** |
| 25 | S1 | PASS | same as call 21 | same as call 21 | **WRONG (repeatable C-1)** |

Key numbers:

- Cloudflare `schema_valid`: 4/5 = 80%.
- Cloudflare semantic accuracy: 1/5 = 20%.
- Cloudflare schema_valid-but-semantically-wrong: 3/4 = 75%.
- Scientific denominator for semantic accuracy: 5 (Cloudflare only), **not** 25.

The aggregate 5/25 = 20% is a raw-call lower bound contaminated by provider transport failures; it is reported here for completeness only.

### 4.3 PROBE-02 — 10 calls across two providers, throttled

| Provider | Calls | HTTP 200 | Schema valid | Schema mismatch | Parse error | HTTP 429 |
|----------|-------|----------|--------------|-----------------|-------------|----------|
| Cloudflare | 5 | 5 | 4 | 1 | 0 | 0 |
| Groq | 5 | 2 | 1 | 0 | 1 | 3 |
| **TOTAL** | 10 | 7 | 5 | 1 | 1 | 3 |

**Cloudflare determinism** across PROBE-01 and PROBE-02:

| Case | PROBE-01 | PROBE-02 | Match |
|------|----------|----------|-------|
| S1 | VALID | VALID | YES |
| S2 | MISMATCH | MISMATCH | YES |
| S3 | VALID | VALID | YES |
| S4 | VALID | VALID | YES |
| S1-repeat | VALID | VALID | YES |

**New failure mode — Groq call 7 (S2):**

- `http_status`: 200
- `finish_reason`: `"length"`
- `content`: `""` (empty)
- `reasoning`: 2000 tokens
- `completion_tokens`: 2000
- `reasoning_tokens`: 2000
- `prompt_tokens`: 1105
- `parse_status`: `"empty_response"`

This is **not** malformed JSON. The model consumed its entire 2000-token completion budget inside internal reasoning and never reached the JSON output stage. We label this failure class `TRUNCATION_CUTOFF` and the underlying pattern *Reasoning Budget Exhaustion*.

### 4.4 Summary of results

| Metric | Value | Denominator |
|--------|-------|-------------|
| Total calls (PROBE-01 + PROBE-02) | 35 | — |
| HTTP 200 | 13 | 35 |
| Schema valid | 10 | 35 |
| Schema mismatch | 2 | 35 |
| Parse error (TRUNCATION_CUTOFF) | 1 | 35 |
| HTTP 4xx | 22 | 35 |
| Transport errors | 0 | 35 |
| Cloudflare semantic accuracy | 1 | 5 (Cloudflare only) |
| Cloudflare schema_valid rate | 4 | 5 (Cloudflare only) |

---

## 5. Failure Taxonomy and Findings

### 5.1 Four-layer failure taxonomy

We separate failures into four independent layers. A failure in one layer does not imply a failure in another.

**Layer 1 — Transport.** HTTP status, network, authentication, rate limit, timeout.

**Layer 2 — Generation.** `finish_reason` and content presence. Classes:

- `GENERATION_COMPLETE` — `finish_reason` ∈ {`stop`, `tool_calls`} and content non-empty.
- `TRUNCATION_CUTOFF` — `finish_reason` = `length`.
- `EMPTY_RESPONSE` — content empty, `finish_reason` ≠ `length`.
- `CONTENT_FILTERED` — `finish_reason` = `content_filter`.
- `OTHER` — any other value.

**Layer 3 — Schema.** JSON parse plus `validate_schema_probe01`. Classes:

- `SCHEMA_VALID` — JSON parses and validator passes.
- `SCHEMA_MISMATCH` — JSON parses and validator fails.
- `MALFORMED_JSON` — content present, not parseable as JSON.
- `NON_JSON_OUTPUT` — content present, prose not JSON.
- `EMPTY_RESPONSE` — no content; attributed to Layer 2.

**Layer 4 — Semantic.** Epistemic correctness of the produced content relative to the frozen reference. Semantic verdicts are assigned by manual comparison; they are **not** inferred from Layer 3.

### 5.2 Finding F1 — Schema validity is not semantic accuracy

Cloudflare's 4/5 schema_valid responses include 3 responses whose content is semantically wrong (calls 21, 23, 25) and 1 that is correct (call 24). The schema_valid rate (80%) is therefore not a proxy for the semantic accuracy rate (20%). A response can parse as JSON, satisfy every field of the schema, and still be epistemically wrong.

### 5.3 Finding F2 — Reasoning Budget Exhaustion is a distinct failure mode

Groq call 7 (S2) returned HTTP 200 with `finish_reason: "length"` and `content: ""`. The model consumed 2000 reasoning tokens and 0 content tokens. The completion budget was exhausted inside the reasoning field, and the JSON output was never produced.

This is **not** malformed JSON. Calling it "malformed JSON" would be scientifically misleading. We therefore:

- Assign the failure to Layer 2 (Generation), class `TRUNCATION_CUTOFF`.
- Record `schema_status: NOT_EVALUATED` at Layer 3.
- Record `is_epistemic_failure: false` at Layer 4.

The underlying pattern — a model spending its entire completion budget on internal reasoning before producing output — is distinct from a model failing to understand the task, from a model producing malformed JSON, and from a model producing a schema-valid but semantically wrong response. It requires its own label and its own remedy (larger completion budget, or lower reasoning effort if supported).

### 5.4 Finding F3 — Cloudflare is deterministic across probes

Cloudflare's schema_valid results match exactly across PROBE-01 and PROBE-02 for all five slots (S1, S2, S3, S4, S1-repeat). This is a reproducibility observation: the provider's behaviour on this task is deterministic across two independent probes separated by a different session and a different throttle regime.

Determinism does not imply correctness. Cloudflare's determinism is in producing the same responses, including the same semantic errors (calls 21 and 25 on S1).

### 5.5 Finding F4 — Provider heterogeneity is large

| Provider | HTTP 200 | Schema valid | Primary failure |
|----------|----------|--------------|-----------------|
| Cloudflare | 5/5 (PROBE-01), 5/5 (PROBE-02) | 4/5, 4/5 | 1 schema_mismatch (S2) |
| Groq | 1/5 (PROBE-01), 2/5 (PROBE-02, throttled) | 1/5, 1/5 | 429 rate limit; 1 TRUNCATION_CUTOFF |
| SambaNova | 0/5 | 0/5 | 402 billing, 429 demand |
| Cohere | 0/5 | 0/5 | 404 model removed |
| OpenRouter | 0/5 | 0/5 | 400 invalid model ID |

Provider heterogeneity is not a limitation of the framework; it is a finding about the operational reality of running LLM evaluations across providers. The framework reports it honestly: per-provider denominators are the scientific unit, and the aggregate is reported for completeness only.

---

## 6. Discussion

### 6.1 Why layered reporting is required

Standard LLM evaluation reports a single accuracy figure per task. When the task requires structured output and the reference is mathematical, a single figure is uninformative: it merges transport failures (which say nothing about the model), generation failures (which say something about the model's token budget), schema failures (which say something about the model's ability to follow format instructions), and semantic failures (which say something about the model's reasoning).

The four-layer taxonomy of Section 5 makes these distinctions explicit. Each layer has its own classes, its own causes, and its own remedies. Reporting the layers independently is not pedantry; it is a precondition for interpretability.

### 6.2 Schema validity as a necessary but insufficient metric

Schema validity is **necessary** for structured evaluation: a response that does not parse cannot be scored. It is **insufficient**: a response that parses may still be wrong. The gap between 4/5 schema_valid and 1/5 semantic accuracy on Cloudflare is exactly the gap between these two properties.

Practitioners who report schema_valid as a proxy for quality should be aware that this substitution is not valid in general. In the present case, it would report 80% where the true figure is 20%.

### 6.3 Reasoning Budget Exhaustion as a failure mode

The Groq call 7 pattern — `finish_reason: "length"`, `content: ""`, `reasoning_tokens: 2000` — is a distinct failure mode. It is not a comprehension failure: the model did not fail to understand the task. It is not a formatting failure: the model did not produce malformed JSON. It is a configuration-coupled failure: the model's reasoning output consumed the entire completion budget, and the required output was never produced.

This failure mode has practical implications. Any evaluation with a fixed `max_completion_tokens` may hit it for models that spend significant tokens on internal reasoning. The remedy is either a larger budget or a reduced reasoning effort; both are configuration changes, not model changes.

### 6.4 Determinism and reproducibility

Cloudflare's determinism across PROBE-01 and PROBE-02 is a positive reproducibility finding. It suggests that the framework, applied twice under independent conditions, produces stable measurements. It does not suggest that the model is correct; it suggests that the model's behaviour is stable.

### 6.5 The role of the frozen protocol

The protocol was locked with SHA-256 74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648. All prompts, cases, and schema were frozen prior to execution. The schema validator was not relaxed to increase schema_valid counts. These choices make the results interpretable as evidence about the model, not about the evaluator.

### 6.6 What the probes do and do not establish

The probes establish that:

- Cloudflare can produce schema_valid responses that are semantically wrong.
- Groq can produce a generation-layer failure (`TRUNCATION_CUTOFF`) that is not malformed JSON.
- Provider heterogeneity in HTTP-level availability is large.
- The framework produces stable measurements across two independent probes.

The probes do **not** establish:

- Any general claim about LLM capability.
- Any general claim about provider reliability.
- Any claim about comprehension from reasoning length.
- Any claim about ATTEMPT-03 feasibility.

---

## 7. Threats to Validity

### 7.1 Construct validity

The framework measures specific responses to specific prompts on specific cases. Construct validity is limited by the choice of cases (single-qubit, four cases), the choice of prompts (one neutral prompt P1), and the choice of schema (eight fields). Generalizing beyond these choices requires additional work.

### 7.2 Internal validity

Semantic verdicts are assigned by manual comparison to the frozen reference. Inter-rater agreement was not measured in the present probes. A future revision should include at least two independent scorers and report agreement.

### 7.3 External validity

The probes use four cases and two prompts. Generalization to other quantum systems, other tasks, or other domains is not claimed. The four-layer taxonomy is proposed as a general reporting practice, not as a general claim about LLMs.

### 7.4 Statistical validity

Sample sizes are small (25 in PROBE-01, 10 in PROBE-02). The probes are pilot-scale; they are not designed for statistical inference. Per-provider denominators are the scientific unit; the aggregate is reported for completeness only.

### 7.5 Provider availability

Four of the five providers in PROBE-01 produced zero HTTP 200 responses due to provider-side failures (billing, model removal, invalid model ID, rate limit). These are not model failures; they limit the statistical power of the probe.

### 7.6 Reproducibility limits

The probes depend on provider APIs whose behaviour may change. Reproducibility of the raw responses is not guaranteed by the framework. The framework guarantees reproducibility of the evaluation: given the same raw responses, the same verdicts are produced.

---

## 8. Non-Claims

We include the following non-claims verbatim, to make explicit what this paper does **not** claim:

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

## 9. Reproducibility

### 9.1 Frozen protocol

- Protocol: `phase2_4_draft.md`
- SHA-256: `74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648`
- Status: LOCKED (2026-12-21)

### 9.2 Artifacts

| Artifact | Path |
|----------|------|
| PROBE-01 manifest | `exp02/probe/probe_manifest.json` |
| PROBE-01 results | `exp02/probe/results/PROBE-01_results.jsonl` |
| PROBE-01 summary | `exp02/probe/results/PROBE-01_summary.json` |
| PROBE-01 report | `exp02/probe/PROBE-01_REPORT_v1.md` |
| PROBE-01 provider triage | `exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md` |
| PROBE-02 manifest | `exp02/probe/probe_manifest_02.json` |
| PROBE-02 results | `exp02/probe/results/PROBE-02_results.jsonl` |
| PROBE-02 summary | `exp02/probe/results/PROBE-02_summary.json` |
| PROBE-02 failure taxonomy | `exp02/probe/PROBE-02_FAILURE_TAXONOMY_v1.md` |
| PROBE-02 report | `exp02/probe/PROBE-02_REPORT_v1.md` |

### 9.3 Code

- `exp02/probe/probe_runner.py` — runner
- `exp02/probe/probe_clients.py` — provider clients
- `exp02/probe/generate_probe_inputs.py` — frozen inputs generator
- `exp01/src/validation.py` — protocol validation

### 9.4 Data

All raw responses, error details, usage metadata, and timing are preserved in the JSONL files listed above. No response has been edited.

---

## 10. Conclusion

We have reported two controlled probes (PROBE-01 and PROBE-02) of large language models on four frozen reference cases drawn from single-qubit quantum measurement theory. The probes separate four layers of potential failure — Transport, Generation, Schema, Semantic — and report them independently.

The central finding is that schema validity is not semantic accuracy. Cloudflare produces 4/5 schema_valid responses, but only 1/5 is semantically correct. A response can parse as JSON, satisfy every field of the schema, and still be epistemically wrong.

A second finding is that Reasoning Budget Exhaustion is a distinct failure mode. Groq call 7 returns HTTP 200 with `finish_reason: "length"`, `content: ""`, and 2000 reasoning tokens. This is not malformed JSON; it is a configuration-coupled failure that requires a larger budget or a reduced reasoning effort.

A third finding is that Cloudflare is deterministic across two independent probes. Determinism does not imply correctness; it implies that the measurement is stable.

A fourth finding is that provider heterogeneity is large. Four of the five providers produced zero HTTP 200 responses due to provider-side failures. These are not model failures; they are operational realities that structured evaluation must report.

The framework is not complete. Semantic verdicts are manual; sample sizes are small; only two prompts are used. The framework is, however, operational, and the four-layer taxonomy is a contribution that generalizes beyond the present probes.

Schema validity is a necessary condition for structured evaluation. It is not a sufficient condition for correctness. Any evaluation that reports only schema_valid is reporting an upper bound on semantic accuracy, not an estimate of it.

---

## References

1. Brown, T., Mann, B., Ryder, N., Subbiah, M., Kaplan, J., Dhariwal, P., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems*, 33, 1877–1901.
2. Blume-Kohout, R. (2010a). Optimal, reliable estimation of quantum states. *New Journal of Physics*, 12(4), 043034.
3. Blume-Kohout, R. (2010b). Hedged maximum likelihood quantum state estimation. *Physical Review Letters*, 105(20), 200504.
4. Christandl, M., & Renner, R. (2012). Reliable quantum state tomography. *Physical Review Letters*, 109(12), 120403.
5. Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika*, 26(4), 404–413.
6. Flammia, S. T., & Liu, Y.-K. (2011). Direct fidelity estimation from few Pauli measurements. *Physical Review Letters*, 106(23), 230501.
7. Gross, D., Liu, Y.-K., Flammia, S. T., Becker, S., & Eisert, J. (2010). Quantum state tomography via compressed sensing. *Physical Review Letters*, 105(15), 150401.
8. Helstrom, C. W. (1976). *Quantum Detection and Estimation Theory*. Academic Press.
9. Hendrycks, D., Burns, C., Basart, S., Zou, A., Mazeika, M., Song, D., & Steinhardt, J. (2021). Measuring massive multitask language understanding. *International Conference on Learning Representations*.
10. Hradil, Z. (1997). Quantum estimation for quantum technology. *Physical Review A*, 55(3), R1561–R1564.
11. Holevo, A. S. (1982). *Probabilistic and Statistical Aspects of Quantum Theory*. North-Holland.
12. Huang, H.-Y., Kueng, R., & Preskill, J. (2020). Predicting many properties of a quantum system from very few measurements. *Nature Physics*, 16(10), 1052–1057.
13. James, D. F. V., Kwiat, P. G., Munro, W. J., & White, A. G. (2001). Measurement of qubits. *Physical Review A*, 64(5), 052312.
14. Kadavath, S., Conerly, T., Askell, A., Henighan, T., Drain, D., Perez, E., et al. (2022). Language models (mostly) know what they know. *arXiv preprint arXiv:2207.05221*.
15. Liang, P., Bommasani, R., Lee, T., Tsipras, D., Soylu, D., Yasunaga, M., et al. (2023). Holistic evaluation of language models. *Transactions on Machine Learning Research*.
16. Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information* (10th anniversary ed.). Cambridge University Press.
17. Paris, M., & Reháček, J. (Eds.). (2004). *Quantum State Estimation*. Lecture Notes in Physics, vol. 649. Springer.
18. Prugovečki, E. (1977). Information-theoretical aspects of quantum measurement. *International Journal of Theoretical Physics*, 16(5), 321–331.
19. Rothenberg, T. J. (1971). Identification in parametric models. *Econometrica*, 39(3), 577–591.
20. Sculley, D., Holt, G., Golovin, D., Davydov, E., Phillips, T., Ebner, D., et al. (2015). Hidden technical debt in machine learning systems. *Advances in Neural Information Processing Systems*, 28, 2503–2511.
21. Srivastava, A., Rastogi, A., Rao, A., Shoeb, A. A. M., Abid, A., Fisch, A., et al. (2023). Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. *Transactions on Machine Learning Research*.
22. Vandenberghe, L., & Boyd, S. (1996). Semidefinite programming. *SIAM Review*, 38(1), 49–95.
23. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems*, 35, 24824–24837.
24. Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., et al. (2021). Improving reproducibility in machine learning research. *Journal of Machine Learning Research*, 22(164), 1–20.
25. Brown, L. D., Cai, T. T., & DasGupta, A. (2001). Interval estimation for a binomial proportion. *Statistical Science*, 16(2), 101–133.

---

**Acknowledgments.** The author thanks the Ronin Institute / Rite of Renaissance for institutional support. The probes reported here were executed on a Termux environment on Android, with API access provided by Cloudflare, Groq, SambaNova, Cohere, and OpenRouter. No external funding was received.

**Data availability.** All artifacts (frozen protocol, manifests, raw results, summaries, reports) are available in the public repository `gitdeeper17/q-epistemic`. The DOI of this version is 10.5281/zenodo.25524326.

**Conflicts of interest.** None declared.
