"""Mocked in-memory 'vector DB' — keyword-overlap retriever standing in for a
real embedding-based vector store (e.g. Chroma/FAISS + embeddings)."""

from dataclasses import dataclass


@dataclass
class Document:
    id: str
    title: str
    content: str
    category: str  # "tech_support" | "how_to_use"


_DOCUMENTS: list[Document] = [
    # tech_support
    Document("ts-1", "App crashes when playing offline downloads",
             "If offline playback crashes, clear the app cache in Settings > Storage, "
             "then re-download the affected tracks. Ensure at least 500MB free space.",
             "tech_support"),
    Document("ts-2", "Audio stalls or stutters over Bluetooth",
             "Bluetooth stutter is usually caused by a codec mismatch. Try switching "
             "audio quality to 'Normal' in Settings > Playback > Streaming Quality.",
             "tech_support"),
    Document("ts-3", "App won't play offline downloads",
             "Offline downloads require the app to verify your subscription license "
             "at least once every 30 days while connected to the internet.",
             "tech_support"),
    Document("ts-4", "Login fails after password reset",
             "After resetting your password, force-quit the app and sign in again. "
             "Cached sessions can hold an expired token for up to 15 minutes.",
             "tech_support"),
    Document("ts-5", "Reset app cache",
             "Go to Settings > Storage > Clear Cache. This does not delete your "
             "downloaded music, only temporary playback and artwork files.",
             "tech_support"),
    Document("ts-6", "App freezes on startup",
             "A frozen startup screen is often caused by a corrupted local database. "
             "Reinstalling the app resolves this in most cases without losing your account data.",
             "tech_support"),
    # how_to_use
    Document("info-1", "Create a playlist",
             "Tap the Library tab, then '+ New Playlist'. Name it, then add songs "
             "from any album, artist, or search result via the '...' menu > Add to Playlist.",
             "how_to_use"),
    Document("info-2", "Download music for offline listening",
             "Open an album or playlist and tap the download icon. Downloaded content "
             "appears under Library > Downloads and plays without an internet connection.",
             "how_to_use"),
    Document("info-3", "Manage family plan seats",
             "Family plan admins can add or remove members from Settings > Family Plan > "
             "Manage Members. Each member needs their own account linked to the plan.",
             "how_to_use"),
    Document("info-4", "Change audio streaming quality",
             "Go to Settings > Playback > Streaming Quality to choose between Normal, "
             "High, and Lossless (Lossless requires a Premium subscription).",
             "how_to_use"),
    Document("info-5", "Cancel or change your subscription plan",
             "Go to Account > Subscription > Manage Plan to upgrade, downgrade, or "
             "cancel. Changes take effect at the start of your next billing cycle.",
             "how_to_use"),
    Document("info-6", "Share a song or playlist with friends",
             "Tap the '...' menu on any song, album, or playlist and choose 'Share' "
             "to send a link via message, email, or other installed apps.",
             "how_to_use"),
]


class SimpleKeywordVectorStore:
    """Fake retriever: scores documents by token overlap with the query."""

    def __init__(self, documents: list[Document]):
        self._documents = documents

    def search(self, query: str, category: str, k: int = 3) -> list[dict]:
        query_tokens = set(query.lower().split())
        scored = []
        for doc in self._documents:
            if doc.category != category:
                continue
            doc_tokens = set((doc.title + " " + doc.content).lower().split())
            overlap = len(query_tokens & doc_tokens)
            score = overlap / max(len(query_tokens), 1)
            if score > 0:
                scored.append((score, doc))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        if not scored:
            # fall back to first k docs in the category so callers always get something
            scored = [(0.0, doc) for doc in self._documents if doc.category == category][:k]
        return [
            {"id": doc.id, "title": doc.title, "content": doc.content, "score": round(score, 3)}
            for score, doc in scored[:k]
        ]


_store = SimpleKeywordVectorStore(_DOCUMENTS)


def get_vector_store() -> SimpleKeywordVectorStore:
    return _store
