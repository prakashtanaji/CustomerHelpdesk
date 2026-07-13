"""Mocked technical-support tools: RAG-backed troubleshooting lookup + ticket creation."""

import uuid
from datetime import datetime

from langchain_core.tools import tool

from tools.vector_store import get_vector_store


@tool
def search_troubleshooting_docs(issue_description: str) -> dict:
    """RAG lookup against the troubleshooting knowledge base for initial self-help steps."""
    results = get_vector_store().search(issue_description, category="tech_support", k=3)
    return {"query": issue_description, "results": results}


@tool
def create_support_ticket(user_id: str, issue_summary: str, priority: str = "normal") -> dict:
    """File a technical support ticket for issues that need human follow-up."""
    return {
        "ticket_id": f"TCK-{uuid.uuid4().hex[:8].upper()}",
        "user_id": user_id,
        "issue_summary": issue_summary,
        "priority": priority,
        "status": "open",
        "created_at": datetime.utcnow().isoformat(),
        "assigned_team": "Technical Support",
    }
