"""Mocked information/documentation tool. TODO: wire search to vector_store."""

from langchain_core.tools import tool


@tool
def search_how_to_docs(query: str) -> dict:
    """RAG lookup against the 'how to use the app' documentation."""
    raise NotImplementedError
