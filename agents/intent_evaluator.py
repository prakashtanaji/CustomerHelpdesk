"""Classifies the incoming user message into an Intent. TODO: build the LLM
classification chain and wire in the mocked Redis cache."""

from agents.schemas import HelpdeskState


async def intent_evaluator_node(state: HelpdeskState) -> dict:
    raise NotImplementedError
