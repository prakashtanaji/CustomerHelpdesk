"""Mocked technical-support tools. TODO: wire search to vector_store and implement ticketing."""

from langchain_core.tools import tool


@tool
def search_troubleshooting_docs(issue_description: str) -> dict:
    """RAG lookup against the troubleshooting knowledge base for initial self-help steps."""
    raise NotImplementedError


@tool
def create_support_ticket(user_id: str, issue_summary: str, priority: str = "normal") -> dict:
    """File a technical support ticket for issues that need human follow-up."""
    raise NotImplementedError
