"""Mocked billing/refund tools. TODO: implement mocked response payloads."""

from langchain_core.tools import tool


@tool
def get_billing_info(user_id: str) -> dict:
    """Look up the user's current subscription plan, last charge amount, and payment status."""
    raise NotImplementedError


@tool
def check_outage_status(region: str) -> dict:
    """Check whether there is a known service outage affecting billing/streaming in a region."""
    raise NotImplementedError


@tool
def get_usage_data(user_id: str) -> dict:
    """Retrieve the user's recent app usage: stream count, active devices, last active date."""
    raise NotImplementedError
