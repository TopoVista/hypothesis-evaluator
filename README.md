# Hypothesis Evaluator

> Turn an early scientific idea into an evidence-aware research direction.

Hypothesis Evaluator is a research-steering application for stress-testing a scientific hypothesis before committing to a project. It maps the nearby literature, identifies overlap and contradiction, scores practical feasibility and likely impact, then proposes and ranks more defensible variants.

## What it does

1. Accepts a plain-language hypothesis.
2. Parses the claim, target context, mechanism, and proposed outcome.
3. Retrieves and maps relevant literature using Semantic Scholar and OpenAlex.
4. Scores novelty, saturation, conflict risk, feasibility, evidence quality, and six impact dimensions.
5. Generates alternative formulations and selects a Pareto frontier of promising directions.
6. Presents the result as an explorable scorecard, evidence map, gap analysis, and recommendation.

The web client has a bundled demonstration state, so it remains explorable when the live API is unavailable. Live evaluations require an OpenAI API key.

## Architecture

```text
Hypothesis → parser → literature cartographer → specialist scorers
           → variant generator → re-scorer → Pareto curator → scorecard
```

- `backend/` — FastAPI service and the multi-agent evaluation pipeline.
- `frontend/` — Next.js interface for entering hypotheses and exploring recommendations.
- `backend/tools/` — Semantic Scholar and OpenAlex integrations with local caching.

## Run locally

Start the API from the project root:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn backend.api:app --reload --port 8000
```

In a second terminal, start the client:

```bash
cd frontend
corepack pnpm install --frozen-lockfile
pnpm dev
```

Create `frontend/.env.local` when the API is not at the default address:

```dotenv
NEXT_PUBLIC_API_BASE=http://localhost:8000
```

## Configuration

| Variable | Where | Purpose |
| --- | --- | --- |
| `OPENAI_API_KEY` | API | Enables live agent evaluations. |
| `SEMANTIC_SCHOLAR_KEY` | API, optional | Raises literature API capacity. |
| `OPENALEX_EMAIL` | API, optional | Identifies OpenAlex requests. |
| `NEXT_PUBLIC_API_BASE` | web client | Base URL for the deployed API. |
| `FRONTEND_ORIGIN` | API | Comma-separated origins allowed by CORS. |

## Deploy

- Deploy `frontend/` to Vercel. The included `frontend/vercel.json` uses Next.js and pnpm.
- Deploy the FastAPI service to Render with `render.yaml`.
- Set `NEXT_PUBLIC_API_BASE` in Vercel to the Render service URL, and set `FRONTEND_ORIGIN` in Render to the Vercel URL.

The API health check is available at `GET /api/health`; evaluations are submitted to `POST /api/run`.

## Scope

Hypothesis Evaluator supports research prioritization, not scientific proof. Its scores should guide investigation and be checked against the cited evidence before decisions are made.
