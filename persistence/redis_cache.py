"""Mocked Redis cache for state caching (e.g. intent classification per session).
Shape mirrors a real redis-py client (get/set/delete) so swapping in a real
Redis connection later is a drop-in change. TODO: implement in-memory storage."""

from typing import Any, Optional


class MockRedisCache:
    def get(self, key: str) -> Optional[Any]:
        raise NotImplementedError

    def set(self, key: str, value: Any, ttl_seconds: Optional[int] = 300) -> None:
        raise NotImplementedError

    def delete(self, key: str) -> None:
        raise NotImplementedError


_cache = MockRedisCache()


def get_cache() -> MockRedisCache:
    return _cache
