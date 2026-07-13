"""Minimal custom trace callback: LLM call count, input/output tokens, and
running token cost ($) logged progressively as each call completes (not just a
final summary), plus tool-call spans. Complements automatic LangSmith tracing
(enabled via env vars in config.py, no code needed here). TODO: implement."""

from langchain_core.callbacks import BaseCallbackHandler


class HelpdeskTraceCallback(BaseCallbackHandler):
    """Instantiate one per request; pass via config={'callbacks': [callback]}."""

    def __init__(self):
        self.llm_call_count = 0
        self.tool_call_count = 0
        self.total_input_tokens = 0
        self.total_output_tokens = 0

    def on_llm_end(self, response, *, run_id, **kwargs):
        # TODO: extract usage, update running totals, and log the running $ total
        # so far (progressive cost, not just an end-of-request summary).
        raise NotImplementedError

    def on_tool_end(self, output, *, run_id, **kwargs):
        raise NotImplementedError

    def estimated_cost_usd(self) -> float:
        raise NotImplementedError

    def summary(self) -> dict:
        raise NotImplementedError
