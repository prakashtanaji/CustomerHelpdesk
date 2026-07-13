from functools import lru_cache

from langchain_anthropic import ChatAnthropic

from config import settings


@lru_cache
def get_llm() -> ChatAnthropic:
    return ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key)
