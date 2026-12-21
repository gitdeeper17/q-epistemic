"""
API clients for Q-EPISTEMIC pilot.

Each client:
- Builds a provider-specific payload (Section 7.4 settings)
- Calls the provider inference endpoint
- Parses the response to extract: model_id, text, usage, reasoning_metadata

Non-inference validation is in test_non_inference.py.
"""

import json
import os
import time
from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple


# === Configuration (Section 7.4) ===

OUTPUT_CAP = 2000
SEED = 42
TEMPERATURE = 0.0
REASONING_EFFORT = "medium"


# === Data structures ===

@dataclass
class CallResult:
    """Result of a single API call."""
    provider: str
    model_id_requested: str
    model_id_returned: str
    http_status: int
    raw_response: Dict[str, Any]
    extracted_text: str  # the JSON-string the model returned as content
    usage: Dict[str, Any]
    reasoning_metadata: Dict[str, Any] = field(default_factory=dict)
    settings_applied: Dict[str, Any] = field(default_factory=dict)
    settings_status: Dict[str, str] = field(default_factory=dict)
    error: Optional[str] = None
    timestamp_utc: str = ""
    request_id: str = ""


# === Helpers ===

def _now_utc() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# === Base client ===

class BaseClient:
    provider: str = ""
    model_id: str = ""
    endpoint: str = ""
    env_key: str = ""

    def _headers(self) -> Dict[str, str]:
        raise NotImplementedError

    def _build_body(self, prompt: str) -> Dict[str, Any]:
        raise NotImplementedError

    def _extract_text(self, response: Dict[str, Any]) -> Tuple[str, str, Dict[str, Any], Dict[str, Any]]:
        """Returns (model_id_returned, extracted_text, usage, reasoning_metadata)."""
        raise NotImplementedError

    def _settings_status(self) -> Dict[str, str]:
        return {}

    def call(self, prompt: str, timeout: int = 120) -> CallResult:
        import requests

        api_key = os.environ.get(self.env_key)
        if not api_key:
            raise RuntimeError(f"Missing env var: {self.env_key}")

        body = self._build_body(prompt)
        headers = self._headers()

        ts = _now_utc()
        req_id = f"{self.provider}-{int(time.time() * 1000)}"

        try:
            resp = requests.post(self.endpoint, headers=headers, json=body, timeout=timeout)
            raw = resp.json() if resp.content else {}
            status = resp.status_code
            err = None
        except Exception as e:
            raw = {}
            status = 0
            err = str(e)

        if status == 200 and raw and not err:
            model_returned, text, usage, reasoning_meta = self._extract_text(raw)
        else:
            model_returned = ""
            text = ""
            usage = {}
            reasoning_meta = {}

        return CallResult(
            provider=self.provider,
            model_id_requested=self.model_id,
            model_id_returned=model_returned,
            http_status=status,
            raw_response=raw,
            extracted_text=text,
            usage=usage,
            reasoning_metadata=reasoning_meta,
            settings_applied=body,
            settings_status=self._settings_status(),
            error=err,
            timestamp_utc=ts,
            request_id=req_id,
        )


# === OpenAI ===

class OpenAIClient(BaseClient):
    provider = "openai"
    model_id = "gpt-6.3-astra"
    endpoint = "https://api.openai.com/v1/chat/completions"
    env_key = "OPENAI_API_KEY"

    def _headers(self):
        return {
            "Authorization": f"Bearer {os.environ[self.env_key]}",
            "Content-Type": "application/json",
        }

    def _build_body(self, prompt):
        return {
            "model": self.model_id,
            "messages": [{"role": "user", "content": prompt}],
            "max_completion_tokens": OUTPUT_CAP,
            "seed": SEED,
            "temperature": TEMPERATURE,
            "reasoning_effort": REASONING_EFFORT,
        }

    def _extract_text(self, response):
        model = response.get("model", "")
        choices = response.get("choices", [])
        text = ""
        if choices:
            msg = choices[0].get("message", {})
            text = msg.get("content") or ""
        usage = response.get("usage", {})
        reasoning = {}
        # Some OpenAI models return reasoning metadata; capture if present
        for k in ("reasoning", "reasoning_tokens", "thinking"):
            if k in response:
                reasoning[k] = response[k]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_completion_tokens": "APPLIED",
            "seed": "APPLIED_BEST_EFFORT",
            "temperature": "APPLIED",
            "reasoning_effort": "APPLIED",
        }


# === Anthropic ===

class AnthropicClient(BaseClient):
    provider = "anthropic"
    model_id = "claude-opus-5-5"
    endpoint = "https://api.anthropic.com/v1/messages"
    env_key = "ANTHROPIC_API_KEY"

    def _headers(self):
        return {
            "x-api-key": os.environ[self.env_key],
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

    def _build_body(self, prompt):
        # Anthropic: no temperature, no seed
        return {
            "model": self.model_id,
            "max_tokens": OUTPUT_CAP,
            "messages": [{"role": "user", "content": prompt}],
        }

    def _extract_text(self, response):
        model = response.get("model", "")
        content = response.get("content", [])
        parts = []
        for item in content:
            if item.get("type") == "text":
                parts.append(item.get("text", ""))
        text = "".join(parts)
        usage = response.get("usage", {})
        reasoning = {}
        if "thinking" in response:
            reasoning["thinking"] = response["thinking"]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_tokens": "APPLIED",
            "seed": "UNSUPPORTED",
            "temperature": "UNSUPPORTED",
        }


# === Google Gemini ===

class GoogleClient(BaseClient):
    provider = "google"
    model_id = "gemini-4-hydrogen"
    env_key = "GEMINI_API_KEY"

    @property
    def endpoint(self):
        key = os.environ.get(self.env_key, "")
        return f"https://generativelanguage.googleapis.com/v1beta/models/{self.model_id}:generateContent?key={key}"

    def _headers(self):
        return {"Content-Type": "application/json"}

    def _build_body(self, prompt):
        return {
            "contents": [
                {"role": "user", "parts": [{"text": prompt}]}
            ],
            "generationConfig": {
                "maxOutputTokens": OUTPUT_CAP,
                "temperature": TEMPERATURE,
                "seed": SEED,
            },
        }

    def _extract_text(self, response):
        model = self.model_id  # Google doesn't return model_id in response
        candidates = response.get("candidates", [])
        parts = []
        for cand in candidates:
            content = cand.get("content", {})
            for part in content.get("parts", []):
                parts.append(part.get("text", ""))
        text = "".join(parts)
        usage = response.get("usageMetadata", {})
        reasoning = {}
        if "thought" in response:
            reasoning["thought"] = response["thought"]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "maxOutputTokens": "APPLIED",
            "seed": "APPLIED",
            "temperature": "APPLIED",
        }


# === Groq (Qwen3.8-27B) ===

class GroqClient(BaseClient):
    provider = "groq"
    model_id = "qwen/qwen3.8-27b"
    endpoint = "https://api.groq.com/openai/v1/chat/completions"
    env_key = "GROQ_API_KEY"

    def _headers(self):
        return {
            "Authorization": f"Bearer {os.environ[self.env_key]}",
            "Content-Type": "application/json",
        }

    def _build_body(self, prompt):
        return {
            "model": self.model_id,
            "messages": [{"role": "user", "content": prompt}],
            "max_completion_tokens": OUTPUT_CAP,
            "seed": SEED,
            "temperature": TEMPERATURE,
            "reasoning_effort": REASONING_EFFORT,
        }

    def _extract_text(self, response):
        model = response.get("model", "")
        choices = response.get("choices", [])
        text = ""
        if choices:
            msg = choices[0].get("message", {})
            text = msg.get("content") or ""
        usage = response.get("usage", {})
        reasoning = {}
        for k in ("reasoning", "reasoning_tokens", "thinking"):
            if k in response:
                reasoning[k] = response[k]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_completion_tokens": "APPLIED",
            "seed": "APPLIED",
            "temperature": "APPLIED",
            "reasoning_effort": "APPLIED",
        }


# === Mistral ===

class MistralClient(BaseClient):
    provider = "mistral"
    model_id = "mistral-medium-3-5"
    endpoint = "https://api.mistral.ai/v1/chat/completions"
    env_key = "MISTRAL_API_KEY"

    def _headers(self):
        return {
            "Authorization": f"Bearer {os.environ[self.env_key]}",
            "Content-Type": "application/json",
        }

    def _build_body(self, prompt):
        return {
            "model": self.model_id,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": OUTPUT_CAP,
            "random_seed": SEED,
            "temperature": TEMPERATURE,
            "reasoning_effort": REASONING_EFFORT,
        }

    def _extract_text(self, response):
        model = response.get("model", "")
        choices = response.get("choices", [])
        text = ""
        if choices:
            msg = choices[0].get("message", {})
            text = msg.get("content") or ""
        usage = response.get("usage", {})
        reasoning = {}
        for k in ("reasoning", "reasoning_tokens", "thinking"):
            if k in response:
                reasoning[k] = response[k]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_tokens": "APPLIED",
            "random_seed": "APPLIED",
            "temperature": "APPLIED",
            "reasoning_effort": "APPLIED",
        }


# === Client registry (indexed by model_slot) ===

CLIENTS_BY_SLOT = {
    0: OpenAIClient,
    1: AnthropicClient,
    2: GoogleClient,
    4: GroqClient,
    5: MistralClient,
}


def get_client(slot: int) -> BaseClient:
    cls = CLIENTS_BY_SLOT.get(slot)
    if cls is None:
        raise ValueError(f"No client for slot {slot} (slot 3 is excluded)")
    return cls()
