"""Human-escalation specialist sub-agent. Strictly limited to human-escalation tools.
TODO: build the LangChain agent (create_react_agent) and node body."""

from agents.schemas import HelpdeskState
from tools.human_escalation_tools import connect_to_human_chat, create_escalation_ticket

HUMAN_INVOLVEMENT_TOOLS = [create_escalation_ticket, connect_to_human_chat]


def build_human_involvement_agent():
    raise NotImplementedError


async def human_involvement_node(state: HelpdeskState) -> dict:
    raise NotImplementedError
