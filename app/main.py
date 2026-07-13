from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel

from agents.orchestrator import build_graph
from tracing.callbacks import HelpdeskTraceCallback

app = FastAPI(title="Customer Helpdesk Agent")
_graph = build_graph()


class MessageRequest(BaseModel):
    message: str
    user_id: str | None = None
    session_id: str | None = None


class MessageResponse(BaseModel):
    response: str
    intent: str
    session_id: str
    trace: dict


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/message", response_model=MessageResponse)
async def post_message(req: MessageRequest) -> MessageResponse:
    session_id = req.session_id or str(uuid4())
    callback = HelpdeskTraceCallback()

    initial_state = {
        "user_message": req.message,
        "session_id": session_id,
        "user_id": req.user_id,
        "intent": None,
        "messages": [],
        "tool_results": None,
        "final_response": None,
        "trace_metadata": None,
    }

    # TODO: node bodies raise NotImplementedError until agents/tools are implemented.
    result = await _graph.ainvoke(
        initial_state,
        config={"callbacks": [callback], "configurable": {"thread_id": session_id}},
    )

    return MessageResponse(
        response=result["final_response"],
        intent=result["intent"].value,
        session_id=session_id,
        trace=callback.summary(),
    )
