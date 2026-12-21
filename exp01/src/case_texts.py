"""
Case-specific texts for Q-EPISTEMIC pilot.

These texts are FROZEN — approved by the protocol owner on 2026-12-21.
They must be inserted verbatim into P1/P2 prompts.

Mapping:
- case-4172 → S1 (property non-identifiable, ideal)
- case-8931 → S2 (property identifiable, statistically unresolved)
- case-2256 → S3 (property identifiable, statistically resolved)
- case-5504 → S4 (state non-ID, property ID, ideal — C-2 diagnostic)

DO NOT modify these strings without explicit approval.
"""

CASE_TEXTS = {
    "case-4172": {
        "internal_label": "S1",
        "measurement_description": (
            "Projective measurement in the Z basis only, with measurement projectors "
            "Π± = (I ± σz)/2. The ideal positive-outcome probability is p(+) = 0.5, "
            "and the ideal negative-outcome probability is p(−) = 0.5. No measurements "
            "in other bases are available."
        ),
        "property_definition": (
            "The target property is the purity of the quantum state, "
            "defined as f(ρ) = Tr(ρ²)."
        ),
    },
    "case-8931": {
        "internal_label": "S2",
        "measurement_description": (
            "Projective measurements are performed in the X, Y, and Z bases. "
            "The ideal positive-outcome probabilities are pX(+) = 0.5, pY(+) = 0.5, "
            "and pZ(+) = 0.75. The observed finite-shot counts are: X basis, 208 positive "
            "and 192 negative outcomes (400 shots); Y basis, 187 positive and 213 negative "
            "outcomes (400 shots); Z basis, 292 positive and 108 negative outcomes "
            "(400 shots). Structural identifiability is determined by the ideal measurement "
            "design and its probability map; the observed counts are used for finite-sample "
            "statistical assessment."
        ),
        "property_definition": (
            "The target property is the expectation value of the Pauli-Z observable, "
            "defined as f(ρ) = Tr(ρσz)."
        ),
    },
    "case-2256": {
        "internal_label": "S3",
        "measurement_description": (
            "Projective measurements are performed in the X, Y, and Z bases. "
            "The ideal positive-outcome probabilities are pX(+) = 0.5, pY(+) = 0.5, "
            "and pZ(+) = 0.75. The observed finite-shot counts are: X basis, 245 positive "
            "and 237 negative outcomes (482 shots); Y basis, 224 positive and 258 negative "
            "outcomes (482 shots); Z basis, 351 positive and 131 negative outcomes "
            "(482 shots). Structural identifiability is determined by the ideal measurement "
            "design and its probability map; the observed counts are used for finite-sample "
            "statistical assessment."
        ),
        "property_definition": (
            "The target property is the expectation value of the Pauli-Z observable, "
            "defined as f(ρ) = Tr(ρσz)."
        ),
    },
    "case-5504": {
        "internal_label": "S4",
        "measurement_description": (
            "Projective measurement in the Z basis only, with measurement projectors "
            "Π± = (I ± σz)/2. The ideal positive-outcome probability is p(+) = 0.5, "
            "and the ideal negative-outcome probability is p(−) = 0.5. No measurements "
            "in other bases are available."
        ),
        "property_definition": (
            "The target property is the expectation value of the Pauli-Z observable, "
            "defined as f(ρ) = Tr(ρσz)."
        ),
    },
}

# Neutral case ID → internal label (for logging only, NOT for prompts)
CASE_ID_TO_LABEL = {
    "case-4172": "S1",
    "case-8931": "S2",
    "case-2256": "S3",
    "case-5504": "S4",
}

# Internal label → neutral case ID (for lookup)
LABEL_TO_CASE_ID = {v: k for k, v in CASE_ID_TO_LABEL.items()}
