from enum import Enum
from typing import Annotated, Optional, TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from pydantic import BaseModel


class Intent(str, Enum):
    REFUND = "REFUND"
    TECHNICAL_SUPPORT = "TECHNICAL_SUPPORT"
    INFORMATION_PROVISION = "INFORMATION_PROVISION"
    HUMAN_INVOLVEMENT = "HUMAN_INVOLVEMENT"


class IntentClassification(BaseModel):
    intent: Intent
    reasoning: Optional[str] = None


class HelpdeskState(TypedDict):
    user_message: str
    session_id: str
    user_id: Optional[str]
    intent: Optional[Intent]
    messages: Annotated[list[BaseMessage], add_messages]
    tool_results: Optional[list[dict]]
    final_response: Optional[str]
    trace_metadata: Optional[dict]
