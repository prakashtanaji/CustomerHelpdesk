"""Classifies the incoming user message into an Intent, caching the result in
the mocked Redis cache so an identical repeated message in the same session
skips re-classification."""

import hashlib

from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate

from agents.llm import get_llm
from agents.schemas import HelpdeskState, Intent, IntentClassification
from persistence.redis_cache import get_cache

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


def _cache_key(session_id: str, message: str) -> str:
    message_hash = hashlib.sha256(message.encode()).hexdigest()[:16]
    return f"intent:{session_id}:{message_hash}"


async def intent_evaluator_node(state: HelpdeskState) -> dict:
    cache = get_cache()
    key = _cache_key(state["session_id"], state["user_message"])

    cached_intent = cache.get(key)
    if cached_intent is not None:
        intent = Intent(cached_intent)
    else:
        chain = _build_chain()
        result: IntentClassification = await chain.ainvoke({"message": state["user_message"]})
        intent = result.intent
        cache.set(key, intent.value)

    return {
        "intent": intent,
        "messages": [HumanMessage(content=state["user_message"])],
    }
