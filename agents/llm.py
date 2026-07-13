from config import settings


def get_llm():
    if settings.llm_provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(model=settings.ollama_model, base_url=settings.ollama_base_url)

    from langchain_anthropic import ChatAnthropic

    return ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key)
