"""Information/documentation specialist sub-agent. Strictly limited to the how-to RAG tool.
TODO: build the LangChain agent (create_react_agent) and node body."""

from agents.schemas import HelpdeskState
from tools.information_tools import search_how_to_docs

INFORMATION_TOOLS = [search_how_to_docs]


def build_information_agent():
    raise NotImplementedError


async def information_node(state: HelpdeskState) -> dict:
    raise NotImplementedError
