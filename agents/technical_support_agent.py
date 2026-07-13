"""Technical-support specialist sub-agent. Strictly limited to technical-support tools.
TODO: build the LangChain agent (create_react_agent) and node body."""

from agents.schemas import HelpdeskState
from tools.technical_support_tools import create_support_ticket, search_troubleshooting_docs

TECHNICAL_SUPPORT_TOOLS = [search_troubleshooting_docs, create_support_ticket]


def build_technical_support_agent():
    raise NotImplementedError


async def technical_support_node(state: HelpdeskState) -> dict:
    raise NotImplementedError
