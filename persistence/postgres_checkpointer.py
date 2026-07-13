"""Mocked Postgres-backed LangGraph checkpointer.

Wraps LangGraph's in-memory `InMemorySaver` (which already implements the full
`BaseCheckpointSaver` contract) and logs each write as if it were persisted to a
Postgres `checkpoints` table. Swap `MockPostgresCheckpointSaver` for
`langgraph.checkpoint.postgres.aio.AsyncPostgresSaver` (same interface) to go live.
"""

import logging

from langgraph.checkpoint.memory import InMemorySaver

logger = logging.getLogger("persistence.postgres_checkpointer")


class MockPostgresCheckpointSaver(InMemorySaver):
    async def aput(self, config, checkpoint, metadata, new_versions):
        thread_id = config.get("configurable", {}).get("thread_id")
        logger.info("mock_postgres: writing checkpoint thread_id=%s to table 'checkpoints'", thread_id)
        return await super().aput(config, checkpoint, metadata, new_versions)


_checkpointer = MockPostgresCheckpointSaver()


def get_checkpointer() -> MockPostgresCheckpointSaver:
    return _checkpointer
