"""Minimal custom trace callback: token usage, call counts, and per-span timing.

LangSmith tracing (spans/cost dashboards) is enabled separately via env vars
(LANGCHAIN_TRACING_V2 etc., see config.py) and needs no code here. This callback
is the lightweight, no-dashboard-required complement: each LLM-call log line
includes the running cumulative $ spent so far in the request (not just that
call's own tokens), so cost visibly progresses as the graph runs.
"""

import json
import logging
import time
from pathlib import Path

from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.outputs import LLMResult

from config import settings

logger = logging.getLogger("tracing.callbacks")

# USD per 1M tokens. Extend as more models are used.
_PRICING = {
    "claude-sonnet-5": {"input": 3.00, "output": 15.00},
}


class HelpdeskTraceCallback(BaseCallbackHandler):
    """Instantiate one per request; pass via config={'callbacks': [callback]}."""

    def __init__(self):
        self.llm_call_count = 0
        self.tool_call_count = 0
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self._span_starts: dict[str, float] = {}

    def _log_event(self, event: str, **fields) -> None:
        record = {"event": event, "timestamp": time.time(), **fields}
        logger.info(json.dumps(record))
        path = Path(settings.trace_log_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    def _extract_usage(self, response: LLMResult) -> dict:
        for generation_list in response.generations:
            for generation in generation_list:
                message = getattr(generation, "message", None)
                usage = getattr(message, "usage_metadata", None) if message else None
                if usage:
                    return {
                        "input_tokens": usage.get("input_tokens", 0),
                        "output_tokens": usage.get("output_tokens", 0),
                    }
        if response.llm_output and "usage" in response.llm_output:
            usage = response.llm_output["usage"]
            return {
                "input_tokens": usage.get("input_tokens", 0),
                "output_tokens": usage.get("output_tokens", 0),
            }
        return {"input_tokens": 0, "output_tokens": 0}

    def on_llm_start(self, serialized, prompts, *, run_id, **kwargs):
        self._span_starts[str(run_id)] = time.monotonic()

    def on_llm_end(self, response: LLMResult, *, run_id, **kwargs):
        elapsed = time.monotonic() - self._span_starts.pop(str(run_id), time.monotonic())
        usage = self._extract_usage(response)
        self.llm_call_count += 1
        self.total_input_tokens += usage["input_tokens"]
        self.total_output_tokens += usage["output_tokens"]
        self._log_event(
            "llm_call",
            elapsed_seconds=round(elapsed, 3),
            call_number=self.llm_call_count,
            running_cost_usd=self.estimated_cost_usd(),
            **usage,
        )

    def on_tool_start(self, serialized, input_str, *, run_id, **kwargs):
        self._span_starts[str(run_id)] = time.monotonic()

    def on_tool_end(self, output, *, run_id, **kwargs):
        elapsed = time.monotonic() - self._span_starts.pop(str(run_id), time.monotonic())
        self.tool_call_count += 1
        self._log_event(
            "tool_call",
            tool=kwargs.get("name"),
            elapsed_seconds=round(elapsed, 3),
        )

    def estimated_cost_usd(self) -> float:
        if settings.llm_provider != "anthropic":
            return 0.0  # local/free providers (e.g. Ollama) have no token cost
        pricing = _PRICING.get(settings.anthropic_model)
        if not pricing:
            return 0.0
        return round(
            (self.total_input_tokens / 1_000_000) * pricing["input"]
            + (self.total_output_tokens / 1_000_000) * pricing["output"],
            6,
        )

    def summary(self) -> dict:
        return {
            "llm_call_count": self.llm_call_count,
            "tool_call_count": self.tool_call_count,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "estimated_cost_usd": self.estimated_cost_usd(),
        }
