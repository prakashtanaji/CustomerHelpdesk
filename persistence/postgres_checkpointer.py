"""Mocked Postgres-backed LangGraph checkpointer. TODO: back this with
langgraph.checkpoint.memory.InMemorySaver (or a real Postgres saver later),
logging each write as if persisted to a Postgres 'checkpoints' table."""


def get_checkpointer():
    return None
