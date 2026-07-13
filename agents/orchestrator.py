"""Multi-agent flow. Sequential routing: the intent evaluator runs first, then
exactly one of the four category sub-agents, then a final response-formatting
step. Parallelism happens WITHIN the billing branch's tool calls (Billing API +
Outage API + Usage Data API called together), not across these branches — only
one category branch ever executes per request.

Checkpointing (persistence/postgres_checkpointer.py) is still a stub returning
None, so graph.compile() runs without persistence for now.
"""

from langgraph.graph import END, StateGraph

from agents.billing_agent import billing_node
from agents.human_involvement_agent import human_involvement_node
from agents.information_agent import information_node
from agents.intent_evaluator import intent_evaluator_node
from agents.schemas import HelpdeskState, Intent
from agents.technical_support_agent import technical_support_node
from persistence.postgres_checkpointer import get_checkpointer


def format_response_node(state: HelpdeskState) -> dict:
    return {
        "final_response": state.get("final_response") or "",
        "trace_metadata": {"intent": state["intent"].value if state["intent"] else None},
    }


def route_by_intent(state: HelpdeskState) -> str:
    return state["intent"].value


def build_graph():
    graph = StateGraph(HelpdeskState)

    graph.add_node("intent_evaluator", intent_evaluator_node)
    graph.add_node("billing", billing_node)
    graph.add_node("technical_support", technical_support_node)
    graph.add_node("information", information_node)
    graph.add_node("human_involvement", human_involvement_node)
    graph.add_node("format_response", format_response_node)

    graph.set_entry_point("intent_evaluator")

    graph.add_conditional_edges(
        "intent_evaluator",
        route_by_intent,
        {
            Intent.REFUND.value: "billing",
            Intent.TECHNICAL_SUPPORT.value: "technical_support",
            Intent.INFORMATION_PROVISION.value: "information",
            Intent.HUMAN_INVOLVEMENT.value: "human_involvement",
        },
    )

    for node in ("billing", "technical_support", "information", "human_involvement"):
        graph.add_edge(node, "format_response")
    graph.add_edge("format_response", END)

    return graph.compile(checkpointer=get_checkpointer())
