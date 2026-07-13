"""Mocked human-escalation tools, kept separate from technical_support_tools.py
so the Human Involvement agent never shares a tool with another category.
TODO: implement mocked response payloads."""

from langchain_core.tools import tool


@tool
def create_escalation_ticket(user_id: str, summary: str) -> dict:
    """Create a ticket specifically for human-agent escalation."""
    raise NotImplementedError


@tool
def connect_to_human_chat(user_id: str, department: str = "general") -> dict:
    """Connect the user to a live human support chat session."""
    raise NotImplementedError
