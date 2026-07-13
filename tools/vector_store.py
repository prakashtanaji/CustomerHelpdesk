"""Mocked 'vector DB' — will back the RAG tools for technical-support and
information docs. TODO: seed mocked documents and implement retrieval scoring."""

from dataclasses import dataclass


@dataclass
class Document:
    id: str
    title: str
    content: str
    category: str  # "tech_support" | "how_to_use"


class SimpleKeywordVectorStore:
    def __init__(self, documents: list[Document]):
        self._documents = documents

    def search(self, query: str, category: str, k: int = 3) -> list[dict]:
        raise NotImplementedError


_store = SimpleKeywordVectorStore(documents=[])


def get_vector_store() -> SimpleKeywordVectorStore:
    return _store
