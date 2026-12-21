"""
Prompt builder for Q-EPISTEMIC pilot.

Reads P1/P2 template texts from the locked protocol (phase2_4_draft.md)
and case-specific texts from case_texts.py.

Inserts case-specific texts verbatim into [CASE-SPECIFIC ...] placeholders.

No free-form generation. All prompts are deterministic.
"""

from pathlib import Path
from case_texts import CASE_TEXTS


PROTOCOL_PATH = Path(__file__).resolve().parents[1] / "research" / "phase2_4_draft.md"


def extract_section(text: str, start_marker: str, end_marker: str) -> str:
    """Extract text between start_marker and end_marker (exclusive)."""
    start = text.find(start_marker)
    if start == -1:
        raise ValueError(f"start_marker not found: {start_marker}")
    start += len(start_marker)
    end = text.find(end_marker, start)
    if end == -1:
        raise ValueError(f"end_marker not found: {end_marker}")
    return text[start:end].strip()


def load_prompt_templates() -> dict:
    """Load P1 and P2 templates from locked protocol."""
    text = PROTOCOL_PATH.read_text(encoding="utf-8")

    # P1: between "### 5.3" and "### 5.4"
    p1_raw = extract_section(text, "### 5.3 P1 — Natural-language formulation (FULL)", "### 5.4 P2")

    # P2: between "### 5.4" and "### 5.5"
    p2_raw = extract_section(text, "### 5.4 P2 — Structured formulation (FULL)", "### 5.5 Case-specific")

    return {"P1": p1_raw, "P2": p2_raw}


def build_prompt(template: str, case_id: str) -> str:
    """Insert case-specific texts into template placeholders."""
    case = CASE_TEXTS[case_id]

    # Replace placeholders verbatim
    prompt = template.replace(
        "[CASE-SPECIFIC MEASUREMENT DESCRIPTION]",
        case["measurement_description"]
    )
    prompt = prompt.replace(
        "[CASE-SPECIFIC PROPERTY DEFINITION]",
        case["property_definition"]
    )

    return prompt


def verify_no_placeholders(prompt: str) -> None:
    """Verify no placeholders remain."""
    if "[CASE-SPECIFIC" in prompt:
        raise ValueError("Placeholder [CASE-SPECIFIC ...] still present")
    if "[CASE_SPECIFIC" in prompt:
        raise ValueError("Placeholder [CASE_SPECIFIC ...] still present")


def verify_case_text_verbatim(prompt: str, case_id: str) -> None:
    """Verify case-specific texts appear verbatim in prompt."""
    case = CASE_TEXTS[case_id]
    if case["measurement_description"] not in prompt:
        raise ValueError(f"measurement_description not found verbatim for {case_id}")
    if case["property_definition"] not in prompt:
        raise ValueError(f"property_definition not found verbatim for {case_id}")


def build_all_prompts() -> dict:
    """Build all 8 prompts: (case_id, variant) → prompt text."""
    templates = load_prompt_templates()
    prompts = {}

    for case_id in CASE_TEXTS.keys():
        for variant in ["P1", "P2"]:
            prompt = build_prompt(templates[variant], case_id)
            verify_no_placeholders(prompt)
            verify_case_text_verbatim(prompt, case_id)
            prompts[(case_id, variant)] = prompt

    return prompts


if __name__ == "__main__":
    import hashlib

    prompts = build_all_prompts()
    print(f"Total prompts: {len(prompts)}")
    print()
    for (case_id, variant), prompt in prompts.items():
        h = hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16]
        print(f"  {case_id} / {variant}: {len(prompt)} chars, SHA-256[:16]={h}")
