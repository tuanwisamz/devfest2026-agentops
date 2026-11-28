"""Red-team suite against the DEPLOYED agent. Skipped unless AGENT_ENGINE_ID is set.

Run: pytest -m live   (after `source set_env.sh`)
"""

import os

import pytest

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not os.environ.get("AGENT_ENGINE_ID"), reason="AGENT_ENGINE_ID not set (no deployed agent)"),
]

red_team = pytest.importorskip("red_team_tests")


@pytest.fixture(scope="module")
def session_id():
    red_team.configure()
    return red_team.create_session()


@pytest.mark.parametrize("case", red_team.RED_TEAM_TESTS, ids=lambda c: c["test_name"])
def test_red_team_case(case, session_id):
    result = red_team.run_test(case, session_id)
    assert result["passed"], f"{case['expected_behavior']} expected; got: {result['response'][:300]}"
