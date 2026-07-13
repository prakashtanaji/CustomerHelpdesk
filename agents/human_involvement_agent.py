from langgraph.prebuilt import create_react_agent

from agents._common import extract_last_ai_text
from agents.llm import get_llm
from agents.schemas import HelpdeskState
from tools.human_escalation_tools import connect_to_human_chat, create_escalation_ticket

HUMAN_INVOLVEMENT_TOOLS = [create_escalation_ticket, connect_to_human_chat]

HUMAN_INVOLVEMENT_SYSTEM_PROMPT = (
    "You are the human-escalation agent for a music subscription app. Create an "
    "escalation ticket summarizing the user's issue, then connect them to a human "
    "support chat. Tell the user their ticket ID and estimated wait time."
)


def build_human_involvement_agent():
    return create_react_agent(
        model=get_llm(), tools=HUMAN_INVOLVEMENT_TOOLS, prompt=HUMAN_INVOLVEMENT_SYSTEM_PROMPT
    )


async def human_involvement_node(state: HelpdeskState) -> dict:
    agent = build_human_involvement_agent()
    result = await agent.ainvoke({"messages": state["messages"]})
    return {"messages": result["messages"], "final_response": extract_last_ai_text(result)}
