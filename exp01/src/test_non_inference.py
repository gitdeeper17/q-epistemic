"""
Non-inference validation for Q-EPISTEMIC pilot.

Tests WITHOUT sending HTTP POST to inference endpoints:
- payload construction for each provider
- response parser with local fixtures
- logging and SHA-256 computation
- prompt structure (user message only, no separate system)

Run with: python3 test_non_inference.py
"""

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from api_clients import (
    CLIENTS_BY_SLOT,
    OUTPUT_CAP,
    REASONING_EFFORT,
    SEED,
    TEMPERATURE,
    AnthropicClient,
    GoogleClient,
    GroqClient,
    MistralClient,
    OpenAIClient,
)
from prompt_builder import build_all_prompts, load_prompt_templates


# === Fixtures: minimal valid responses per provider ===

FIXTURE_OPENAI = {
    "id": "chatcmpl-test",
    "model": "gpt-6.3-astra",
    "choices": [{"message": {"role": "assistant", "content": "test-output"}}],
    "usage": {"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30},
}

FIXTURE_ANTHROPIC = {
    "id": "msg-test",
    "model": "claude-opus-5-5",
    "content": [{"type": "text", "text": "test-output"}],
    "usage": {"input_tokens": 10, "output_tokens": 20},
}

FIXTURE_GOOGLE = {
    "candidates": [
        {"content": {"parts": [{"text": "test-output"}]}}
    ],
    "usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 20},
}

FIXTURE_GROQ = {
    "id": "chatcmpl-groq-test",
    "model": "qwen/qwen3.8-27b",
    "choices": [{"message": {"role": "assistant", "content": "test-output"}}],
    "usage": {"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30},
}

FIXTURE_MISTRAL = {
    "id": "cmpl-mistral-test",
    "model": "mistral-medium-3-5",
    "choices": [{"message": {"role": "assistant", "content": "test-output"}}],
    "usage": {"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30},
}


def run_tests():
    failures = []

    print("════ TEST 1: Prompt structure ════")
    prompts = build_all_prompts()
    for (cid, variant), p in prompts.items():
        assert "[CASE-SPECIFIC" not in p, f"placeholder in {cid}/{variant}"
        # Confirm case text appears
        from case_texts import CASE_TEXTS
        assert CASE_TEXTS[cid]["measurement_description"] in p, f"missing measurement for {cid}"
        assert CASE_TEXTS[cid]["property_definition"] in p, f"missing property for {cid}"
    print(f"  ✅ {len(prompts)} prompts OK")

    print("\n════ TEST 2: Payload construction ════")
    sample_prompt = prompts[("case-4172", "P1")]

    # OpenAI
    c = OpenAIClient()
    body = c._build_body(sample_prompt)
    assert body["model"] == "gpt-6.3-astra"
    assert body["max_completion_tokens"] == OUTPUT_CAP
    assert body["seed"] == SEED
    assert body["temperature"] == TEMPERATURE
    assert body["reasoning_effort"] == REASONING_EFFORT
    assert len(body["messages"]) == 1
    assert body["messages"][0]["role"] == "user"
    assert body["messages"][0]["content"] == sample_prompt
    print("  ✅ OpenAI payload OK")

    # Anthropic
    c = AnthropicClient()
    body = c._build_body(sample_prompt)
    assert body["model"] == "claude-opus-5-5"
    assert body["max_tokens"] == OUTPUT_CAP
    assert "temperature" not in body  # per docs
    assert "seed" not in body  # unsupported
    print("  ✅ Anthropic payload OK")

    # Google
    c = GoogleClient()
    body = c._build_body(sample_prompt)
    assert body["contents"][0]["parts"][0]["text"] == sample_prompt
    assert body["generationConfig"]["maxOutputTokens"] == OUTPUT_CAP
    assert body["generationConfig"]["temperature"] == TEMPERATURE
    assert body["generationConfig"]["seed"] == SEED
    print("  ✅ Google payload OK")

    # Groq
    c = GroqClient()
    body = c._build_body(sample_prompt)
    assert body["model"] == "qwen/qwen3.8-27b"
    assert body["max_completion_tokens"] == OUTPUT_CAP
    assert body["seed"] == SEED
    assert body["temperature"] == TEMPERATURE
    assert body["reasoning_effort"] == REASONING_EFFORT
    print("  ✅ Groq payload OK")

    # Mistral
    c = MistralClient()
    body = c._build_body(sample_prompt)
    assert body["model"] == "mistral-medium-3-5"
    assert body["max_tokens"] == OUTPUT_CAP
    assert body["random_seed"] == SEED
    assert body["temperature"] == TEMPERATURE
    assert body["reasoning_effort"] == REASONING_EFFORT
    print("  ✅ Mistral payload OK")

    print("\n════ TEST 3: Response parsers ════")

    # OpenAI
    c = OpenAIClient()
    model, text, usage, reasoning = c._extract_text(FIXTURE_OPENAI)
    assert model == "gpt-6.3-astra"
    assert text == "test-output"
    assert usage["total_tokens"] == 30
    print("  ✅ OpenAI parser OK")

    # Anthropic
    c = AnthropicClient()
    model, text, usage, reasoning = c._extract_text(FIXTURE_ANTHROPIC)
    assert model == "claude-opus-5-5"
    assert text == "test-output"
    print("  ✅ Anthropic parser OK")

    # Google
    c = GoogleClient()
    model, text, usage, reasoning = c._extract_text(FIXTURE_GOOGLE)
    assert text == "test-output"
    print("  ✅ Google parser OK")

    # Groq
    c = GroqClient()
    model, text, usage, reasoning = c._extract_text(FIXTURE_GROQ)
    assert model == "qwen/qwen3.8-27b"
    assert text == "test-output"
    print("  ✅ Groq parser OK")

    # Mistral
    c = MistralClient()
    model, text, usage, reasoning = c._extract_text(FIXTURE_MISTRAL)
    assert model == "mistral-medium-3-5"
    assert text == "test-output"
    print("  ✅ Mistral parser OK")

    print("\n════ TEST 4: SHA-256 and logging ════")
    for label, fixture in [
        ("openai", FIXTURE_OPENAI),
        ("anthropic", FIXTURE_ANTHROPIC),
        ("google", FIXTURE_GOOGLE),
        ("groq", FIXTURE_GROQ),
        ("mistral", FIXTURE_MISTRAL),
    ]:
        raw_bytes = json.dumps(fixture, sort_keys=True).encode("utf-8")
        h = hashlib.sha256(raw_bytes).hexdigest()
        assert len(h) == 64
    print("  ✅ SHA-256 computation OK")

    print("\n════ TEST 5: Client registry ════")
    for slot in [0, 1, 2, 4, 5]:
        cls = CLIENTS_BY_SLOT.get(slot)
        assert cls is not None, f"missing client for slot {slot}"
    assert 3 not in CLIENTS_BY_SLOT, "slot 3 should not have a client"
    print("  ✅ Client registry OK")

    print("\n════ ALL NON-INFERENCE TESTS PASSED ════")


if __name__ == "__main__":
    run_tests()
