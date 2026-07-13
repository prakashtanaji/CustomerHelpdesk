from langgraph.prebuilt import create_react_agent

from agents._common import extract_last_ai_text
from agents.llm import get_llm
from agents.schemas import HelpdeskState
from tools.billing_tools import check_outage_status, get_billing_info, get_usage_data

BILLING_TOOLS = [get_billing_info, check_outage_status, get_usage_data]

BILLING_SYSTEM_PROMPT = (
    "You are the billing/refund specialist agent for a music subscription app. "
    "Always call get_billing_info, check_outage_status, and get_usage_data together "
    "(in the same turn) before responding, so you can evaluate the refund request "
    "holistically. Then explain your refund decision clearly and concisely to the user."
)


def build_billing_agent():
    # create_react_agent binds ONLY these tools to the model — the LLM's tool schema
    # never includes another category's tools, so it cannot call them.
    return create_react_agent(model=get_llm(), tools=BILLING_TOOLS, prompt=BILLING_SYSTEM_PROMPT)


async def billing_node(state: HelpdeskState) -> dict:
    agent = build_billing_agent()
    result = await agent.ainvoke({"messages": state["messages"]})
    return {"messages": result["messages"], "final_response": extract_last_ai_text(result)}
