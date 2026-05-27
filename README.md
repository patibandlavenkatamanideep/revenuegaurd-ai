# RevenueGuard AI

> Real-time revenue leakage & renewal risk detection agent powered by LangGraph, pgvector RAG, and Redis Streams.

## Quick Start

```bash
cp .env.example .env
# Fill in OPENAI_API_KEY, ANTHROPIC_API_KEY, LANGSMITH_API_KEY
docker compose up
```

- API docs: http://localhost:8000/docs
- Dashboard: http://localhost:3000

## Architecture

```
Event Sources (mocks)
       │
       ▼
Redis Streams ──► FastAPI Consumer (worker)
                        │
                        ▼
              LangGraph Agent Graph
         ┌─────────────────────────────────┐
         │  event_ingest                   │
         │  → context_retriever (RAG)      │
         │  → risk_classifier (LLM)        │
         │  → reasoner (CoT + citations)   │
         │  → evidence_fetcher             │
         │  → action_proposer              │
         │  → human_approval  ← INTERRUPT  │
         │  → outcome_logger               │
         └─────────────────────────────────┘
                        │
             ┌──────────┴───────────┐
             ▼                      ▼
     RAG (pgvector)          Actions + Eval Log
```

## Core Workflows

| # | Workflow | Trigger |
|---|---|---|
| 1 | Contract vs Invoice mismatch | `invoice.created` |
| 2 | Discount policy violation | `deal.closed` |
| 3 | Renewal risk (low usage + bad sentiment) | `usage.report` |
| 4 | Upsell opportunity (usage spike) | `usage.spike` |
| 5 | Late payment risk | `payment.overdue` |

## Phase Progress

- [x] Phase 0: Repo & structure
- [ ] Phase 1: Synthetic data (500+ labeled events)
- [ ] Phase 2: RAG layer
- [ ] Phase 3: LangGraph agent
- [ ] Phase 4: Redis Streams real-time ingestion
- [ ] Phase 5: Evaluation harness
- [ ] Phase 6: Next.js frontend
- [ ] Phase 7: Action layer
- [ ] Phase 8: Tests & demo
- [ ] Phase 9: Docker deployment

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI 0.115 + Python 3.12 |
| Agent | LangGraph (HITL checkpointing) |
| Database | PostgreSQL 16 + pgvector |
| RAG | LangChain + hybrid search |
| Streaming | Redis Streams |
| LLM | OpenAI gpt-4o + Claude fallback |
| Frontend | Next.js 15 + Tailwind + shadcn/ui |
| Observability | LangSmith + structlog |
| Deployment | Docker Compose |
