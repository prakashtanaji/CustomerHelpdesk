"""Smoke tests exercising the full graph end-to-end. Require a real
ANTHROPIC_API_KEY in .env — these make live LLM calls, no mocking framework used.
Checkpointing/tracing are still stubs (persistence/, tracing/callbacks.py) but
aren't exercised by calling build_graph().invoke() directly, so these tests
don't depend on them being implemented yet."""

import asyncio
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
    result = asyncio.run(
        graph.ainvoke(state, config={"configurable": {"thread_id": state["session_id"]}})
    )

    assert result["intent"] == expected_intent
    assert result["final_response"]
