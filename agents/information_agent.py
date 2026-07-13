from langgraph.prebuilt import create_react_agent

from agents._common import extract_last_ai_text
from agents.llm import get_llm
from agents.schemas import HelpdeskState
from tools.information_tools import search_how_to_docs

INFORMATION_TOOLS = [search_how_to_docs]

INFORMATION_SYSTEM_PROMPT = (
    "You are the documentation/how-to specialist agent for a music subscription app. "
    "Use search_how_to_docs to find relevant documentation and answer the user's "
    "question clearly, citing the steps from the docs."
)


def build_information_agent():
    return create_react_agent(model=get_llm(), tools=INFORMATION_TOOLS, prompt=INFORMATION_SYSTEM_PROMPT)


async def information_node(state: HelpdeskState) -> dict:
    agent = build_information_agent()
    result = await agent.ainvoke({"messages": state["messages"]})
    return {"messages": result["messages"], "final_response": extract_last_ai_text(result)}
