from langchain_core.messages import AIMessage


def extract_last_ai_text(agent_result: dict) -> str:
    for message in reversed(agent_result["messages"]):
        if isinstance(message, AIMessage) and message.content:
            return message.content if isinstance(message.content, str) else str(message.content)
    return ""
