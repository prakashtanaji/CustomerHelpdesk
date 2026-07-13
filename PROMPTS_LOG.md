# Prompts Log

Running log of the build instructions given to Claude Code for this project, kept for later learning/reference. Not imported by any runtime code.

## 2026-07-12

**Initial request:**
> Create a multi agent project to accept input from user of a music subscription mobile app used by many.
>
> The agent will use multiple sub agents and ran in parallel and sequential pattern (use your best judgement to begin with).
>
> There will be multiple sub agents
> (1) Intent evaluator (Returns Refund, TechnicalSupport, Information provision, Human involvement as enum(dataclass)
> (2) Different tools uses for based on the Intent reply and strictly limited to tools mapping to the result Intent
>
> This step can run in parallel. Tools for
> - Billing: Billing API, Outage, Usage DataAPI;
> - Technical support: Provide Initial troubleshoot info via RAG, Create Ticket to Support;
> - Information: Provide documentation on Music App usage from the RAG->vectorDB (mocked for now);
> - Human: Create Ticket API, Connect to support person chat app.
>
> Project structure -
> - All Tools and RAG can be mocked now into separate folder called 'tools'.
> - Create all agents under folder 'agents', including the main Orchestrator.
> - Create SubAgents using LangChain and Orchestration/Flow using LangGraph.
> - Enable very minimal basic trace logging using LangSmith
>   - include token cost, input and output tokens, spans across tools, RAGs, responses generation and number of calls to model.
>
> Note: Keep track of the prompt issued hence forth and capture in an appropriate file for the later learning purpose.

**Clarifications given (via question prompts):** Python; LangChain + LangGraph; Anthropic Claude via `langchain-anthropic`; minimal FastAPI `POST /message` endpoint as the input interface; yes, keep a running prompts log in this file.

**Mid-build addition:**
> Add micked Redis cache for state caching and PostgresSQL for checkpointing

Interpreted as: mocked in-memory stand-ins (matching the project's "everything mocked" convention) for a Redis cache and a Postgres-backed LangGraph checkpointer — not real Redis/Postgres connections.

**Mid-build addition:**
> containerize the agent to be deployed as a container hosted on K8

Interpreted as: add a Dockerfile and basic Kubernetes manifests (Deployment, Service, ConfigMap, Secret template) for the FastAPI app.

**Correction — never commit env files:**
> Dont checkin the file or include in code repo teh file .env.exmaple ever. It contains API Keys
> Make sure not to add the contenet of file .env.example to the code base repo ever. add to .gitignore

Both `.env` and `.env.example` were added to `.gitignore`; `.env.example` is kept locally only and its contents (variable names) are documented directly in `README.md` instead of via a committed template file.

**Correction — git workflow:**
> After all done: Create a feature branch and checkin initial codes ith comments "Initial scafolding with high level structure for agent" and then create PR to merge to main.master and review PR and merge.

**Correction — scope of the initial commit:**
> Initial code should be very simple and very minimal / The initial code should be very simple and very minimal

Clarified via question prompt: the initial scaffolding commit should be **true skeleton/stubs only** — folder structure, type/interface definitions (`Intent` enum, `HelpdeskState`), the LangGraph node/edge wiring shape, and function signatures with `raise NotImplementedError` bodies. No working mocked-data logic, prompts, caching, or tracing logic in this first commit; that lands in incremental follow-up commits/PRs.

**Deferred requirement — progressive cost display:**
> Show be Token cost/$ so far and as progressing

Clarified via question prompt: once `tracing/callbacks.py` is implemented (a later PR, not this scaffolding commit), each LLM-call log line should include the **running cumulative $ total for the request so far**, not just that call's own token counts — cost should visibly accumulate as the graph runs, not only appear as an end-of-request summary.
