# CLAUDE.md – RevenueGuard AI

**Project Name:** RevenueGuard AI (Real-Time Revenue Leakage & Renewal Risk Agent)  
**Version:** 1.0 (May 2026)  
**Goal:** Build a production-grade real-time AI agent that detects revenue leakage, renewal risk, discount violations, late payments, churn signals, and upsell opportunities across CRM, invoices, contracts, usage, and support data.

## PROJECT MISSION (NEVER FORGET)

RevenueGuard AI monitors live business events and, for every event, does:
1. Pulls full context (contract, pricing policy, history).
2. Classifies risk type with evidence.
3. Ranks severity.
4. Explains reasoning with citations.
5. Proposes concrete human-approved action.
6. Logs outcome for evaluation.

One-line pitch:
> "RevenueGuard AI is a real-time RevOps agent that detects revenue leakage and renewal risk across heterogeneous systems with RAG-backed reasoning, human approval workflows, and full evaluation metrics."

---

## TECH STACK (MANDATORY – DO NOT CHANGE)

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python 3.12) |
| Agent Framework | LangGraph (stateful, human-in-the-loop) |
| Database | PostgreSQL 16 + pgvector |
| RAG | pgvector + LangChain |
| Event Streaming | Redis Streams (primary) |
| LLM | OpenAI gpt-4o + Anthropic Claude fallback + cost-aware routing |
| Frontend | Next.js 15 (App Router) + Tailwind + shadcn/ui |
| Observability | LangSmith + structlog + custom metrics |
| Deployment | Docker Compose |
| Evaluation | Custom RDAB-style harness |

---

## ARCHITECTURE OVERVIEW

```
Event Sources (mocks)
       │
       ▼
Redis Streams ──► FastAPI Consumer
                        │
                        ▼
              LangGraph Agent Graph
              ┌────────────────────────────────────────┐
              │  event_ingest → context_retriever      │
              │       → risk_classifier → reasoner     │
              │       → evidence_fetcher               │
              │       → action_proposer                │
              │       → human_approval (interrupt)     │
              │       → outcome_logger                 │
              └────────────────────────────────────────┘
                        │
             ┌──────────┴──────────┐
             ▼                     ▼
     RAG (pgvector)         Actions (Slack/Email/CRM)
     contracts, policies    + Evaluation Logging
     invoices, usage
```

---

## CORE WORKFLOWS (MVP – IMPLEMENT THESE 5 FIRST)

| # | Workflow | Trigger Event |
|---|---|---|
| 1 | Contract vs Invoice mismatch (under-billing / leakage) | `invoice.created` |
| 2 | Discount policy violation | `deal.closed` |
| 3 | Renewal risk (low usage + negative support sentiment) | `usage.report` + `ticket.resolved` |
| 4 | Upsell opportunity (usage spike) | `usage.spike` |
| 5 | Late payment risk on high-value accounts | `payment.overdue` |

---

## MONOREPO STRUCTURE

```
revenueguard-ai/
├── CLAUDE.md
├── README.md
├── docker-compose.yml
├── .env.example
├── .gitignore
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── app/
│   │   ├── main.py               # FastAPI entrypoint
│   │   ├── config.py             # Pydantic Settings
│   │   ├── api/                  # REST + SSE endpoints
│   │   ├── agent/                # LangGraph graph + nodes
│   │   │   ├── graph.py          # Main agent graph definition
│   │   │   ├── state.py          # AgentState TypedDict
│   │   │   └── nodes/            # One file per graph node
│   │   ├── rag/                  # Ingestion + retrieval
│   │   ├── streaming/            # Redis Streams consumer/producer
│   │   ├── db/                   # SQLAlchemy models + migrations
│   │   ├── models/               # Pydantic v2 schemas
│   │   └── utils/                # LLM router, logging
│   └── evaluator/                # RDAB eval harness
├── frontend/
│   └── src/
│       ├── app/                  # Next.js App Router pages
│       ├── components/           # EventFeed, ReasoningTrace, etc.
│       └── lib/                  # API client, types
├── synthetic-data/
│   ├── generate_events.py        # Produces 500+ labeled events
│   ├── generate_contracts.py
│   └── generate_policies.py
└── docker/
    ├── postgres/init.sql
    └── redis/redis.conf
```

---

## CODING RULES (STRICT)

- All Python code must be type-hinted and use **Pydantic v2** models
- Use **structlog** for structured JSON logging throughout
- Every agent decision must emit a **LangSmith** trace
- Never hard-code API keys — always use `.env` + Pydantic Settings
- All 5 MVP workflows must be demo-able with `docker compose up`
- FastAPI endpoints must have OpenAPI docs (`/docs`)
- TypeScript: strict mode, no `any`

---

## PHASE CHECKLIST

- [ ] Phase 0: Repo & structure ← **YOU ARE HERE**
- [ ] Phase 1: Synthetic data (500+ events with ground-truth labels)
- [ ] Phase 2: RAG layer (contract + policy ingestion, hybrid search)
- [ ] Phase 3: LangGraph agent (all 8 nodes, HITL checkpointing)
- [ ] Phase 4: Real-time Redis Streams ingestion
- [ ] Phase 5: Evaluation harness (precision, recall, cost, latency)
- [ ] Phase 6: Next.js frontend (live feed, traces, approve/reject)
- [ ] Phase 7: Action layer (Slack/Email/CRM simulated)
- [ ] Phase 8: Tests + demo video
- [ ] Phase 9: Docker + deployment

---

## SUCCESS CRITERIA

- Live event → full agent run in **< 8 seconds** average
- Human can approve/reject in UI
- Evaluation dashboard shows **> 90% precision** on test set
- Cost-aware routing is visible and logged per-run
- Demo shows 3+ different risk types caught in real time
