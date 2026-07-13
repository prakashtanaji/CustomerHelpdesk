"""Mocked Redis cache — an in-memory dict standing in for a real `redis-py` client.
Swap `MockRedisCache` for `redis.Redis(...)` (same get/set/delete shape) to go live."""

import time
from typing import Any, Optional


class MockRedisCache:
    def __init__(self):
        self._store: dict[str, tuple[Any, Optional[float]]] = {}

    def get(self, key: str) -> Optional[Any]:
        entry = self._store.get(key)
        if entry is None:
            return None
        value, expires_at = entry
        if expires_at is not None and time.monotonic() > expires_at:
            del self._store[key]
            return None
        return value

    def set(self, key: str, value: Any, ttl_seconds: Optional[int] = 300) -> None:
        expires_at = time.monotonic() + ttl_seconds if ttl_seconds else None
        self._store[key] = (value, expires_at)

    def delete(self, key: str) -> None:
        self._store.pop(key, None)


_cache = MockRedisCache()


def get_cache() -> MockRedisCache:
    return _cache
