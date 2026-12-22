# Integrity — SHA-256 Checksums

This directory contains SHA-256 checksums for the Q-EPISTEMIC v0.2.0 release.

## Files

| File | Purpose |
|---|---|
| `SHA256SUMS` | Comprehensive checksums for all v0.2.0 artifacts (protocol, paper, probes, code, docs) |
| `SHA256SUMS.protocol_only.bak` | Archived: protocol-only checksums (8 files, v0.2.0 initial) |

## Verification

```bash
cd /storage/emulated/0/Download/q-epistemic
sha256sum -c integrity/SHA256SUMS
```

All entries should report OK.

Contents of SHA256SUMS

The comprehensive checksum file covers:

· Protocol (7) — locked protocol, amendments, stratification, validation, model availability, protocol_sha256.txt
· Data (5) — S1–S4 reference cases + manifest
· Config (2) — execution_order.json, provider_model_mapping.json
· Source (4) — prompt_builder.py, case_texts.py, validation.py, api_clients.py
· Paper v0.2.0 (4) — PDF, MD, HTML, CSS
· PROBE-01 + PROBE-02 (14) — manifests, inputs, authorizations, reports, taxonomy, raw results, summaries
· Root (4) — README.md, CITATION.cff, CHANGELOG.md, LICENSE
· ATTEMPT-03 (2) — capacity assessment, design review

Total: ~42 files.

Locked protocol

· File: exp01/research/phase2_4_draft.md
· SHA-256: 74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648
· Status: LOCKED (2026-12-21)

Paper v0.2.0

· File: paper/v0.2.0/QEPISTEMIC_PAPER_v0.2.0.pdf
· SHA-256: 7ec8834b9609cfc59b94e6008ef50ab3b43449f4fb42e2409ad0b2a1349eb915
· DOI: 10.5281/zenodo.25524326

Notes

· Any modification to a file listed in SHA256SUMS invalidates its entry.
· Recompute with sha256sum -c integrity/SHA256SUMS after any change.
· The SHA256SUMS.protocol_only.bak file is preserved for historical traceability.
