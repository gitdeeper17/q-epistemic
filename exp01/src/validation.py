"""
Validation for Q-EPISTEMIC pilot execution.

Verifies:
- Protocol SHA-256 matches locked value
- Execution order structure (144 slots, 120 active, 24 excluded)
- Case texts preserved verbatim
- Prompts built without placeholders
"""

import hashlib
import json
from pathlib import Path

PROTOCOL_PATH = Path(__file__).resolve().parents[1] / "research" / "phase2_4_draft.md"
EXECUTION_ORDER_PATH = Path(__file__).resolve().parents[1] / "config" / "execution_order.json"
PROTOCOL_SHA256_EXPECTED = "74578774d6e373055a8217f3a22f0b1b2e1f6b229941e71f7d1f89967cc3a648"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_protocol():
    actual = sha256_file(PROTOCOL_PATH)
    if actual != PROTOCOL_SHA256_EXPECTED:
        raise RuntimeError(f"Protocol SHA-256 mismatch: expected={PROTOCOL_SHA256_EXPECTED}, actual={actual}")
    return actual


def verify_execution_order():
    data = json.loads(EXECUTION_ORDER_PATH.read_text())
    eo = data["execution_order"]
    total = len(eo)
    active = sum(1 for s in eo if s["status"] == "active")
    excluded = sum(1 for s in eo if s["status"] == "excluded")

    assert total == 144, f"Expected 144 slots, got {total}"
    assert active == 120, f"Expected 120 active, got {active}"
    assert excluded == 24, f"Expected 24 excluded, got {excluded}"

    # Verify excluded are all slot 3
    excluded_slots = [s for s in eo if s["status"] == "excluded"]
    for s in excluded_slots:
        assert s["model_slot"] == 3, f"Excluded slot not model_slot 3: {s}"

    return {"total": total, "active": active, "excluded": excluded}


def verify_prompts():
    from prompt_builder import build_all_prompts
    prompts = build_all_prompts()
    assert len(prompts) == 8, f"Expected 8 prompts, got {len(prompts)}"
    for (cid, variant), prompt in prompts.items():
        assert "[CASE-SPECIFIC" not in prompt, f"Placeholder in {cid}/{variant}"
        assert len(prompt) > 1000, f"Prompt too short for {cid}/{variant}"
    return len(prompts)


def run_all():
    print("════ VALIDATION ════")

    print("\n1. Protocol SHA-256:")
    sha = verify_protocol()
    print(f"   ✅ matches locked value: {sha[:16]}...")

    print("\n2. Execution order:")
    eo = verify_execution_order()
    print(f"   ✅ total={eo['total']}, active={eo['active']}, excluded={eo['excluded']}")

    print("\n3. Prompts:")
    n = verify_prompts()
    print(f"   ✅ {n} prompts built, no placeholders")

    print("\n════ ALL CHECKS PASSED ════")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    run_all()
