"""Regression tests for the live-capture test setup helpers.

These live in a separate module from ``test_live_capture.py`` because that
module is skipped wholesale unless live testing is enabled; the setup helpers
must remain verifiable without the live host utilities.
"""

from __future__ import annotations

import pytest

from tests.test_live_capture import _require_env


def test_require_env_fails_when_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DCC_MCP_TRACY_TEST_REGRESSION_VAR", raising=False)
    with pytest.raises(pytest.fail.Exception):
        _require_env("DCC_MCP_TRACY_TEST_REGRESSION_VAR")


def test_require_env_returns_value(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DCC_MCP_TRACY_TEST_REGRESSION_VAR", "tool-path")
    assert _require_env("DCC_MCP_TRACY_TEST_REGRESSION_VAR") == "tool-path"
