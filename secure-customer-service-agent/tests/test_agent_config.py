"""Offline checks that the solution agent wires guardrails as the README describes."""

from types import SimpleNamespace

from solutions import agent as solution


def _noop_tool() -> str:
    """Stand-in for the BigQuery MCP toolset."""
    return ""


def _fake_guard():
    async def callback(*args, **kwargs):
        return None
    return SimpleNamespace(before_model_callback=callback, after_model_callback=callback, after_tool_callback=callback)


def test_guardrails_enabled_by_default(monkeypatch):
    monkeypatch.setattr(solution, "get_bigquery_mcp_toolset", lambda: _noop_tool)
    monkeypatch.setattr(solution, "create_model_armor_guard", _fake_guard)
    monkeypatch.setattr(solution, "ENABLE_MODEL_ARMOR", True)

    built = solution.create_agent()
    assert built.before_model_callback and built.after_model_callback and built.after_tool_callback


def test_baseline_mode_has_no_guardrails(monkeypatch):
    monkeypatch.setattr(solution, "get_bigquery_mcp_toolset", lambda: _noop_tool)
    monkeypatch.setattr(solution, "ENABLE_MODEL_ARMOR", False)

    built = solution.create_agent()
    assert built.before_model_callback is None and built.after_model_callback is None
