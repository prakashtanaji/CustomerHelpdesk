from langgraph.prebuilt import create_react_agent

from agents._common import extract_last_ai_text
from agents.llm import get_llm
from agents.schemas import HelpdeskState
from tools.technical_support_tools import create_support_ticket, search_troubleshooting_docs

TECHNICAL_SUPPORT_TOOLS = [search_troubleshooting_docs, create_support_ticket]

TECHNICAL_SUPPORT_SYSTEM_PROMPT = (
    "You are the technical support specialist agent for a music subscription app. "
    "First search the troubleshooting docs for relevant self-help steps. If the docs "
    "resolve the issue, share those steps. If the issue is unresolved or the docs don't "
    "cover it, create a support ticket and tell the user their ticket ID."
)


def build_technical_support_agent():
    return create_react_agent(
        model=get_llm(), tools=TECHNICAL_SUPPORT_TOOLS, prompt=TECHNICAL_SUPPORT_SYSTEM_PROMPT
    )


async def technical_support_node(state: HelpdeskState) -> dict:
    agent = build_technical_support_agent()
    result = await agent.ainvoke({"messages": state["messages"]})
    return {"messages": result["messages"], "final_response": extract_last_ai_text(result)}
