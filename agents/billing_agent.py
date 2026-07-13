"""Billing/refund specialist sub-agent. Strictly limited to billing tools.
TODO: build the LangChain agent (create_react_agent) and node body."""

from agents.schemas import HelpdeskState
from tools.billing_tools import check_outage_status, get_billing_info, get_usage_data

BILLING_TOOLS = [get_billing_info, check_outage_status, get_usage_data]


def build_billing_agent():
    raise NotImplementedError


async def billing_node(state: HelpdeskState) -> dict:
    raise NotImplementedError
