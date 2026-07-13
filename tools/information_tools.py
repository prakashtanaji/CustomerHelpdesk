"""Mocked information/documentation tool backed by the shared fake vector store."""

from langchain_core.tools import tool

from tools.vector_store import get_vector_store


@tool
def search_how_to_docs(query: str) -> dict:
    """RAG lookup against the 'how to use the app' documentation."""
    results = get_vector_store().search(query, category="how_to_use", k=3)
    return {"query": query, "results": results}
