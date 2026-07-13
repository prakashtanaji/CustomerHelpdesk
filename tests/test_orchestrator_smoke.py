"""Smoke tests exercising the full graph end-to-end. TODO: unskip once the
agent/tool node bodies are implemented (they currently raise NotImplementedError)."""

import uuid

import pytest

from agents.orchestrator import build_graph
from agents.schemas import Intent

CASES = [
    ("I was charged twice this month, I want a refund", Intent.REFUND),
    ("The app crashes every time I try to play an offline download", Intent.TECHNICAL_SUPPORT),
    ("How do I create a playlist?", Intent.INFORMATION_PROVISION),
    ("I need to talk to a real person about my account", Intent.HUMAN_INVOLVEMENT),
]


@pytest.mark.skip(reason="Node bodies not implemented yet - initial scaffolding only")
@pytest.mark.parametrize("message,expected_intent", CASES)
def test_routes_to_expected_intent_and_responds(message, expected_intent):
    graph = build_graph()
    state = {
        "user_message": message,
        "session_id": str(uuid.uuid4()),
        "user_id": "test-user",
        "intent": None,
        "messages": [],
        "tool_results": None,
        "final_response": None,
        "trace_metadata": None,
    }
    result = graph.invoke(state, config={"configurable": {"thread_id": state["session_id"]}})

    assert result["intent"] == expected_intent
    assert result["final_response"]
