"""Classifies the incoming user message into an Intent.

TODO: wire in the mocked Redis cache (persistence/redis_cache.py) once it's
implemented, to skip re-classifying an identical repeated message in-session.
"""

from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate

from agents.llm import get_llm
from agents.schemas import HelpdeskState, IntentClassification

INTENT_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are the intent-classification agent for a music subscription app's customer "
     "helpdesk. Classify the user's message into exactly one intent:\n"
     "- REFUND: billing charges, double charges, wanting money back, subscription cost disputes\n"
     "- TECHNICAL_SUPPORT: app bugs, crashes, playback issues, login problems\n"
     "- INFORMATION_PROVISION: how to use a feature, general 'how do I' questions\n"
     "- HUMAN_INVOLVEMENT: explicit requests to talk to a person/human agent, or issues "
     "too sensitive/complex for automated handling"),
    ("human", "{message}"),
])


def _build_chain():
    return INTENT_PROMPT | get_llm().with_structured_output(IntentClassification)


async def intent_evaluator_node(state: HelpdeskState) -> dict:
    chain = _build_chain()
    result: IntentClassification = await chain.ainvoke({"message": state["user_message"]})
    return {
        "intent": result.intent,
        "messages": [HumanMessage(content=state["user_message"])],
    }
