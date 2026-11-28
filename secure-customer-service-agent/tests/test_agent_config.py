"""Offline checks that the agent wires guardrails as the README describes."""

from types import SimpleNamespace

import pytest

from agent import agent as agent_module


@pytest.fixture
def module():
    return agent_module


def _noop_tool() -> str:
    """Stand-in for the BigQuery MCP toolset."""
    return ""


def _fake_guard():
    async def callback(*args, **kwargs):
        return None
    return SimpleNamespace(before_model_callback=callback, after_model_callback=callback, after_tool_callback=callback)


def test_guardrails_enabled_by_default(module, monkeypatch):
    monkeypatch.setattr(module, "get_bigquery_mcp_toolset", lambda: _noop_tool)
    monkeypatch.setattr(module, "create_model_armor_guard", _fake_guard)
    monkeypatch.setattr(module, "ENABLE_MODEL_ARMOR", True)

    built = module.create_agent()
    assert built.before_model_callback and built.after_model_callback and built.after_tool_callback


def test_baseline_mode_has_no_guardrails(module, monkeypatch):
    monkeypatch.setattr(module, "get_bigquery_mcp_toolset", lambda: _noop_tool)
    monkeypatch.setattr(module, "ENABLE_MODEL_ARMOR", False)

    built = module.create_agent()
    assert built.before_model_callback is None and built.after_model_callback is None
