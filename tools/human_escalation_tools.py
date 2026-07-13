"""Mocked human-escalation tools. Kept separate from technical_support_tools.py
so the Human Involvement agent never shares a tool with another category."""

import random
import uuid
from datetime import datetime

from langchain_core.tools import tool


@tool
def create_escalation_ticket(user_id: str, summary: str) -> dict:
    """Create a ticket specifically for human-agent escalation."""
    return {
        "ticket_id": f"ESC-{uuid.uuid4().hex[:8].upper()}",
        "user_id": user_id,
        "summary": summary,
        "status": "open",
        "created_at": datetime.utcnow().isoformat(),
        "assigned_team": "Human Escalations",
    }


@tool
def connect_to_human_chat(user_id: str, department: str = "general") -> dict:
    """Connect the user to a live human support chat session."""
    return {
        "session_id": str(uuid.uuid4()),
        "user_id": user_id,
        "department": department,
        "queue_position": random.randint(1, 5),
        "estimated_wait_minutes": random.randint(2, 15),
        "agent_name": None,
    }
