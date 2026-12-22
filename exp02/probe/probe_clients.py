"""
PROBE-01 — Provider Clients (Strata A/B/C)

Four clients for PROBE-01 providers not present in exp01/src/api_clients.py:
  - SambaNovaClient  (stratum B)
  - CohereClient     (stratum B)
  - OpenRouterClient (stratum B)
  - CloudflareClient (stratum C)

Design:
  - Inherits attributes (provider, model_id, endpoint, env_key) from api_clients.BaseClient
  - Provides: _headers(), _build_body(), _extract_text(), _settings_status()
  - Does NOT provide call(): HTTP execution is owned by probe_runner.py
    (which records real status_code, allowlisted headers, raw body on JSON failure,
     latency via time.monotonic(), and error category)

Constraints:
  - No modification to exp01/src/api_clients.py (ATTEMPT-02 preserved)
  - No API keys stored in code
  - No retries
  - No fallback to other models
  - Model IDs frozen verbatim from probe_manifest.json

Run local checks only:
    python3 -m py_compile exp02/probe/probe_clients.py
    python3 -c "import sys; sys.path.insert(0, 'exp02/probe'); import probe_clients"
"""

import os
import sys
from pathlib import Path

# Reuse BaseClient and constants from locked api_clients.py
_EXP01_SRC = Path(__file__).resolve().parents[2] / "exp01" / "src"
sys.path.insert(0, str(_EXP01_SRC))

from api_clients import BaseClient, OUTPUT_CAP, SEED, TEMPERATURE  # noqa: E402


# ─── Stratum B: SambaNova (OpenAI-compatible) ────────────────────────────────

class SambaNovaClient(BaseClient):
    provider = "sambanova"
    model_id = "gpt-oss-120b"
    endpoint = "https://api.sambanova.ai/v1/chat/completions"
    env_key = "SAMBANOVA_API_KEY"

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
            "temperature": TEMPERATURE,
            "seed": SEED,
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
            "temperature": "APPLIED",
            "seed": "APPLIED_BEST_EFFORT",
        }


# ─── Stratum B: Cohere (v2 /chat — non-OpenAI shape) ─────────────────────────

class CohereClient(BaseClient):
    provider = "cohere"
    model_id = "command-r-plus"
    endpoint = "https://api.cohere.com/v2/chat"
    env_key = "COHERE_API_KEY"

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
            "temperature": TEMPERATURE,
        }

    def _extract_text(self, response):
        model = response.get("model", "")
        text = ""
        msg = response.get("message", {})
        content = msg.get("content", [])
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))
        text = "".join(parts)
        usage = response.get("usage", {})
        reasoning = {}
        for k in ("thinking", "reasoning"):
            if k in response:
                reasoning[k] = response[k]
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_tokens": "APPLIED",
            "temperature": "APPLIED",
            "seed": "UNSUPPORTED",
        }


# ─── Stratum B: OpenRouter (OpenAI-compatible) ───────────────────────────────

class OpenRouterClient(BaseClient):
    provider = "openrouter"
    model_id = "meta-llama/llama-3.3-70b:free"
    endpoint = "https://openrouter.ai/api/v1/chat/completions"
    env_key = "OPENROUTER_API_KEY"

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
            "temperature": TEMPERATURE,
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
            "temperature": "APPLIED",
            "seed": "UNSUPPORTED",
        }


# ─── Stratum C: Cloudflare Workers AI (different shape) ─────────────────────

class CloudflareClient(BaseClient):
    provider = "cloudflare"
    model_id = "@cf/meta/llama-3.3-70b-instruct-fp8-fast"
    env_key = "CLOUDFLARE_API_TOKEN"

    @property
    def endpoint(self):
        account_id = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
        if not account_id:
            raise RuntimeError("Missing CLOUDFLARE_ACCOUNT_ID")
        return (
            "https://api.cloudflare.com/client/v4/accounts/"
            f"{account_id}/ai/run/{self.model_id}"
        )

    def _headers(self):
        return {
            "Authorization": f"Bearer {os.environ[self.env_key]}",
            "Content-Type": "application/json",
        }

    def _build_body(self, prompt):
        return {
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": OUTPUT_CAP,
            "temperature": TEMPERATURE,
        }

    def _extract_text(self, response):
        model = self.model_id  # Cloudflare does not echo model in response
        result = response.get("result", {}) or {}
        text = result.get("response", "") or ""
        usage = result.get("usage", {}) or {}
        reasoning = {}
        return model, text, usage, reasoning

    def _settings_status(self):
        return {
            "max_tokens": "APPLIED",
            "temperature": "APPLIED",
            "seed": "UNSUPPORTED",
        }


# ─── Registry ────────────────────────────────────────────────────────────────

PROBE_CLIENTS = {
    "sambanova": SambaNovaClient,
    "cohere": CohereClient,
    "openrouter": OpenRouterClient,
    "cloudflare": CloudflareClient,
}

# Frozen model IDs — must match probe_manifest.json verbatim
FROZEN_MODEL_IDS = {
    "sambanova": "gpt-oss-120b",
    "cohere": "command-r-plus",
    "openrouter": "meta-llama/llama-3.3-70b:free",
    "cloudflare": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
}


def get_probe_client(provider: str) -> BaseClient:
    """Return a PROBE-01 client instance for the given provider."""
    cls = PROBE_CLIENTS.get(provider)
    if cls is None:
        raise ValueError(f"No PROBE-01 client for provider={provider!r}")
    return cls()
