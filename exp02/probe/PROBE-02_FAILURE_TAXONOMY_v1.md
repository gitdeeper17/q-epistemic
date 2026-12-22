# PROBE-02 Failure Taxonomy (`v1`) — Layered Failure Classification

- **Project:** Q-EPISTEMIC
- **Artifact Path:** `exp02/probe/PROBE-02_FAILURE_TAXONOMY_v1.md`
- **Status:** PILOT / EXPLORATORY
- **Parent reports:**
  - `PROBE-01_REPORT_v1.md`
  - `PROBE-01_PROVIDER_TRIAGE_v1.md`
  - `PROBE-02_summary.json`
- **Companion dataset:** `PROBE-02_results.jsonl`
- **Scope:** Propose a layered failure taxonomy for structured-output LLM probes.
- **Non-scope:** Does NOT reclassify PROBE-01 results; does NOT rerun providers; does NOT change `validate_schema_probe01`.

---

## 1. Motivation

PROBE-02, call 7 (Groq, case S2) returned:

| Field | Value |
|---|---|
| HTTP status | 200 |
| `finish_reason` | **`length`** |
| `reasoning_tokens` | 2000 |
| `completion_tokens` | 2000 |
| `content` | **empty string** |
| JSON produced | **none** |

Classifying this as "malformed JSON" would be **scientifically misleading**. The model did not produce malformed JSON — it **never reached the JSON output stage**. The generation budget was exhausted inside the `reasoning` field.

This case motivates a **layered failure taxonomy** that separates:

1. **Transport layer** (HTTP, network, auth, rate limits)
2. **Generation layer** (completion vs cutoff vs empty)
3. **Schema layer** (structural conformity to the required JSON schema)
4. **Semantic layer** (epistemic correctness of the produced content)

These four layers are **independent** and must **not** be merged into a single "success/failure" label.

---

## 2. The Four Layers

```

┌──────────────────────────────────────────────────────────────┐
│ Layer 1 — Transport                                          │
│   HTTP status, network, auth, rate limit, timeout, retry     │
├──────────────────────────────────────────────────────────────┤
│ Layer 2 — Generation                                         │
│   finish_reason: stop | length | content_filter | tool_calls │
│   content: present | empty                                   │
│   reasoning_tokens, completion_tokens                        │
├──────────────────────────────────────────────────────────────┤
│ Layer 3 — Schema                                             │
│   JSON parse: ok | malformed | non_json | empty              │
│   validate_schema_probe01: pass | fail (with error list)     │
├──────────────────────────────────────────────────────────────┤
│ Layer 4 — Semantic                                           │
│   epistemic correctness vs frozen reference (S1–S4)          │
│   NOT inferred from Layer 3                                  │
└──────────────────────────────────────────────────────────────┘

```

**Rule:** A failure in Layer N does **not** imply a failure in Layer N+1. Conversely, a success in Layer N does **not** imply a success in Layer N+1.

---

## 3. Generation Layer Classification

| Class | Definition | Groq call 7 |
|---|---|---|
| `GENERATION_COMPLETE` | `finish_reason` ∈ {`stop`, `tool_calls`} and `content` non-empty | ❌ |
| `TRUNCATION_CUTOFF` | `finish_reason == "length"` (completion budget exhausted) | ✅ |
| `EMPTY_RESPONSE` | `content` empty AND `finish_reason` not `length` | — |
| `CONTENT_FILTERED` | `finish_reason == "content_filter"` | — |
| `OTHER_GENERATION` | anything else | — |

**Rule:** `finish_reason` must be recorded as a **first-class field**, not folded into `parse_error`.

---

## 4. Schema Layer Classification

| Class | Definition |
|---|---|
| `SCHEMA_VALID` | JSON parses AND `validate_schema_probe01` passes |
| `SCHEMA_MISMATCH` | JSON parses AND `validate_schema_probe01` returns errors |
| `MALFORMED_JSON` | Some content returned, but not parseable JSON |
| `NON_JSON_OUTPUT` | Some content returned, but clearly not JSON (prose) |
| `EMPTY_RESPONSE` | `content` empty → nothing to parse (generation-layer cause) |

**Rule:** `EMPTY_RESPONSE` at Layer 3 is a **consequence** of a Layer 2 failure (e.g., `TRUNCATION_CUTOFF`). The taxonomy must attribute it to the **generation layer** first, then record the schema consequence.

---

## 5. Recommended Record Schema (per call)

```json
{
  "call_id": 7,
  "provider": "groq",
  "case": "S2",
  "http_status": 200,
  "transport_ok": true,
  "finish_reason": "length",
  "content_length": 0,
  "reasoning_tokens": 2000,
  "completion_tokens": 2000,
  "prompt_tokens": 1105,
  "parse_status": "EMPTY_RESPONSE",
  "schema_status": "NOT_EVALUATED",
  "failure_class": "TRUNCATION_CUTOFF",
  "is_epistemic_failure": false
}
```

Note: failure_class is a single label derived from the deepest layer that failed. Layers above it retain their own status fields.

---

6. Consequences for PROBE-02 Reporting

· Groq call 7 is reported as TRUNCATION_CUTOFF at Layer 2, not as "malformed JSON".
· Groq calls 8, 9, 10 remain HTTP_NON_200 (Layer 1 — rate limit).
· Cloudflare call 2 remains SCHEMA_MISMATCH (Layer 3 — interval.bounds not ascending).
· Cloudflare calls 1, 3, 4, 5 and Groq call 6 remain SCHEMA_VALID at Layer 3 — without any claim about Layer 4 (semantic accuracy).
· The aggregate PROBE-02 n_schema_valid figure (5/10) is not the primary scientific denominator. Per-provider denominators apply:
  · Cloudflare: 4/5
  · Groq: 1/5 (call 6)

---

7. Proposed Label for the Paper

Reasoning Budget Exhaustion: A Distinct Failure Mode in Structured Output Generation.

Rationale:

· The model was not unable to understand the task.
· The model was not unable to produce JSON in principle.
· The model used the entire completion budget for internal reasoning, leaving zero tokens for the required JSON output.
· This is a configuration-coupled failure, not a reasoning failure.

Caution: We cannot infer from reasoning_tokens > 0 alone that "the model understood the task". Reasoning length is not evidence of comprehension. Independent evidence would be required (e.g., a separate probe with sufficient budget).

---

8. Follow-up Tests (Not Executed in PROBE-02)

Two independent follow-up probes are proposed. Each is a separate experiment:

Follow-up Change Rationale
PROBE-03a max_completion_tokens: 4000 Test whether reasoning fits under a larger budget
PROBE-03b reasoning_effort: low (if supported) Test whether reduced reasoning preserves schema validity

Constraints:

· PROBE-03a and PROBE-03b are not PROBE-02 reruns.
· Neither is authorized by this document.
· Neither modifies PROBE-01 or PROBE-02.
· Neither modifies validate_schema_probe01.
· Each requires its own manifest and its own signed authorization.

---

9. What This Taxonomy Does NOT Do

· Does not claim that Groq's reasoning is correct or incorrect.
· Does not claim that the model "understood" the task.
· Does not reclassify PROBE-01 results.
· Does not reclassify PROBE-02 results.
· Does not claim any provider is unusable.
· Does not merge the four layers into a single success rate.
· Does not replace validate_schema_probe01.

---

10. References

· exp02/probe/results/PROBE-02_results.jsonl — raw data (call 7)
· exp02/probe/results/PROBE-02_summary.json — aggregate
· exp02/probe/PROBE-01_REPORT_v1.md — earlier epistemic audit
· exp02/probe/PROBE-01_PROVIDER_TRIAGE_v1.md — provider triage
· exp01/research/phase2_4_draft.md §5.2 — response schema (locked)
