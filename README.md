# CustomerHelpdesk

An Agent to ingest users/customers request, detrmine intent, call tools to extract transactional data, refer to  Business rules , run deterministic logic to advice on refund, run validattion and execute result action

## Status

Implemented: mocked tools + RAG vector store (`tools/`), the intent evaluator and all four sub-agents (`agents/`), and the orchestrator graph (`agents/orchestrator.py`) — `POST /message` can run end-to-end for intent classification and tool-using responses given a real `ANTHROPIC_API_KEY`.

Still stubbed (`raise NotImplementedError` or a no-op): the mocked Redis cache and mocked Postgres checkpointer (`persistence/`), and the custom trace callback (`tracing/callbacks.py`) — so `app/main.py`'s `/message` endpoint will currently fail on `callback.summary()`. Calling `agents.orchestrator.build_graph().invoke(...)` directly (as the smoke tests do) works without those. See `PROMPTS_LOG.md` for the build history.

## Architecture (target)

A multi-agent customer support system for a music subscription app, built with **LangChain** (sub-agents) + **LangGraph** (orchestration). All external systems (billing, outage, ticketing, RAG/vector DB, human chat, Redis, Postgres) will be mocked in-process — there's nothing to stand up besides this app.

```
POST /message
      |
      v
intent_evaluator  --(Intent enum, cached in mocked Redis)-->
      |
      +--REFUND---------------> billing (Billing API + Outage API + Usage Data API, called in parallel)
      +--TECHNICAL_SUPPORT----> technical_support (RAG troubleshooting + Create Ticket)
      +--INFORMATION_PROVISION-> information (RAG how-to docs)
      +--HUMAN_INVOLVEMENT-----> human_involvement (Escalation Ticket + Connect to human chat)
      |
      v
format_response --> END
```

Exactly one sub-agent branch runs per request (the intent evaluator returns a single `Intent` enum value). Parallelism happens *within* the billing branch's tool calls, not across branches. Each sub-agent is bound to only its own category's tools (`langgraph.prebuilt.create_react_agent(model, tools=<category-only>)`), so a sub-agent structurally cannot call another category's tool.

- `agents/` — the `Intent` enum, all sub-agents, and the `orchestrator.py` LangGraph `StateGraph`.
- `tools/` — mocked Billing/Outage/Usage APIs, mocked ticketing/chat APIs, and a mocked in-memory "vector DB" (`tools/vector_store.py`) shared by the two RAG tools.
- `persistence/` — mocked Redis cache (`redis_cache.py`, used to cache intent classification per session) and a mocked Postgres-backed LangGraph checkpointer (`postgres_checkpointer.py`, wraps LangGraph's in-memory saver). Swap these for `redis-py` / `langgraph.checkpoint.postgres` to go live.
- `tracing/callbacks.py` — a minimal custom callback logging LLM call count, input/output tokens, estimated cost, tool call count, and per-call timing to console + `logs/trace.log`, in addition to automatic LangSmith tracing (enabled via env vars, no code required).
- `app/main.py` — the FastAPI entrypoint (`POST /message`, `GET /health`).

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create a `.env` file yourself in the project root (it is git-ignored and never committed — see `config.py` for the full list of settings it can hold):

```
ANTHROPIC_API_KEY=sk-ant-your-key-here
ANTHROPIC_MODEL=claude-sonnet-5
LANGCHAIN_TRACING_V2=false
LANGCHAIN_API_KEY=
LANGCHAIN_PROJECT=customer-helpdesk
APP_HOST=0.0.0.0
APP_PORT=8000
LOG_LEVEL=INFO
TRACE_LOG_PATH=logs/trace.log
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

```bash
curl -X POST http://localhost:8000/message \
  -H "Content-Type: application/json" \
  -d '{"message": "I was charged twice this month, I want a refund"}'
```

Once implemented, the response will include `response`, `intent`, `session_id`, and a `trace` object (LLM call count, token usage, running cost, tool call count) — right now this call raises `NotImplementedError` inside the graph.

Enable LangSmith tracing by setting `LANGCHAIN_TRACING_V2=true` and `LANGCHAIN_API_KEY` in `.env` (this part already works, independent of the node stubs).

The smoke tests are marked `@pytest.mark.skip` until node bodies are implemented:

```bash
pytest tests/test_orchestrator_smoke.py
```

## Container / Kubernetes

```bash
docker build -t customer-helpdesk:latest .
docker run --env-file .env -p 8000:8000 customer-helpdesk:latest
```

Kubernetes manifests are under `k8s/` (Deployment, Service, ConfigMap, and a Secret template — create the real Secret with `kubectl create secret generic helpdesk-secrets --from-literal=ANTHROPIC_API_KEY=... `, don't commit real values). Apply with:

```bash
kubectl apply -f k8s/configmap.yaml -f k8s/secret.yaml -f k8s/deployment.yaml -f k8s/service.yaml
```

