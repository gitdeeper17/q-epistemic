"""
PROBE-01 — Local tests for probe_clients.py
No network calls. Tests only:
  1. No client defines call()
  2. Cloudflare rejects missing CLOUDFLARE_ACCOUNT_ID
  3. Cloudflare extracts result.response
  4. Model IDs match frozen values verbatim
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from probe_clients import (
    SambaNovaClient, CohereClient, OpenRouterClient, CloudflareClient,
    PROBE_CLIENTS, FROZEN_MODEL_IDS,
)


def test_no_call_method():
    """Each PROBE-01 client must NOT define its own call()."""
    for name, cls in PROBE_CLIENTS.items():
        assert "call" not in cls.__dict__, f"{name} defines call()"
    print("  PASS: no client defines call()")


def test_cloudflare_missing_account_id():
    """Cloudflare endpoint property must raise if CLOUDFLARE_ACCOUNT_ID missing."""
    old = os.environ.pop("CLOUDFLARE_ACCOUNT_ID", None)
    try:
        c = CloudflareClient()
        try:
            _ = c.endpoint
            print("  FAIL: endpoint did not raise on missing CLOUDFLARE_ACCOUNT_ID")
            sys.exit(1)
        except RuntimeError as e:
            assert "CLOUDFLARE_ACCOUNT_ID" in str(e), f"unexpected message: {e}"
            print("  PASS: Cloudflare endpoint raises on missing CLOUDFLARE_ACCOUNT_ID")
    finally:
        if old is not None:
            os.environ["CLOUDFLARE_ACCOUNT_ID"] = old


def test_cloudflare_extract_text():
    """Cloudflare extraction must read result.response (not top-level response)."""
    c = CloudflareClient()
    fixture = {
        "result": {
            "response": "test-output",
            "usage": {"prompt_tokens": 10, "completion_tokens": 20},
        },
        "success": True,
    }
    model, text, usage, reasoning = c._extract_text(fixture)
    assert text == "test-output", f"expected 'test-output', got {text!r}"
    assert usage.get("prompt_tokens") == 10, f"unexpected usage: {usage}"
    print("  PASS: Cloudflare extracts result.response correctly")


def test_frozen_model_ids():
    """Each client's model_id must match FROZEN_MODEL_IDS verbatim."""
    for name, cls in PROBE_CLIENTS.items():
        assert cls.model_id == FROZEN_MODEL_IDS[name], (
            f"{name}: model_id={cls.model_id!r} != frozen={FROZEN_MODEL_IDS[name]!r}"
        )
    print("  PASS: all 4 model IDs match frozen values verbatim")


def run_all():
    print("=" * 60)
    print("PROBE-01 local tests for probe_clients.py")
    print("=" * 60)
    test_no_call_method()
    test_cloudflare_missing_account_id()
    test_cloudflare_extract_text()
    test_frozen_model_ids()
    print("=" * 60)
    print("ALL LOCAL TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    run_all()
