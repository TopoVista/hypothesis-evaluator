# Hypothesis Evaluator

**[Open the live application](https://hypothesis-evaluator.vercel.app)** · **[API health](https://hypothesis-evaluator-api.onrender.com/api/health)**

Hypothesis Evaluator is a research-steering workspace for pressure-testing an early scientific idea before a team commits to it. It retrieves nearby literature, separates novelty from saturation, surfaces contradiction risk, scores feasibility and impact, and ranks clearer hypothesis variants.

## What it does

- Breaks a plain-language hypothesis into its claim, mechanism, context, and expected outcome.
- Searches Semantic Scholar and OpenAlex, then maps nearby evidence and gaps.
- Scores novelty, conflict risk, feasibility, evidence quality, and six impact dimensions.
- Produces alternative formulations and a Pareto-ranked shortlist instead of a single opaque verdict.
- Keeps the interface explorable with bundled demonstration data when the live AI workflow is unavailable.

```mermaid
flowchart LR
  H[Research hypothesis] --> P[Claim parser]
  P --> L[Literature cartographer]
  L --> S[Specialist scorers]
  S --> V[Variant generator]
  V --> R[Re-score and Pareto rank]
  R --> UI[Evidence map and scorecard]
```

## Architecture

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Web client | Next.js, React, TypeScript | Input, scorecards, evidence map, and recommendation views. |
| API | FastAPI, Uvicorn | `POST /api/run` and `GET /api/health`. |
| Evaluation pipeline | Python, LangGraph, OpenAI | Structured analysis, scoring, and hypothesis variants. |
| Evidence sources | Semantic Scholar, OpenAlex | Literature discovery with local caching. |
| Hosting | Vercel + Render | Static/Next frontend and public FastAPI service. |

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn backend.api:app --reload --port 8000
```

In another terminal:

```bash
cd frontend
corepack pnpm install --frozen-lockfile
pnpm dev
```

Set `NEXT_PUBLIC_API_BASE=http://localhost:8000` in `frontend/.env.local` when needed.

## Configuration and data handling

| Variable | Used by | Purpose |
| --- | --- | --- |
| `OPENAI_API_KEY` | API | Enables live AI-assisted evaluations. |
| `SEMANTIC_SCHOLAR_KEY` | API | Optional higher-capacity literature access. |
| `OPENALEX_EMAIL` | API | Optional OpenAlex identification. |
| `NEXT_PUBLIC_API_BASE` | Vercel build | Public API base URL. |
| `FRONTEND_ORIGIN` | Render API | Allowed Vercel origin(s), comma-separated. |

No provider key is committed to this repository. The deployed API health endpoint is public, but a live model-backed evaluation requires the service owner to configure `OPENAI_API_KEY` in Render.

## Deployment

- **Frontend:** [Vercel](https://hypothesis-evaluator.vercel.app), built from `frontend/` with pnpm and Next.js.
- **Backend:** [Render](https://hypothesis-evaluator-api.onrender.com/api/health), built from `requirements.txt` and started with Uvicorn.
- **CORS:** the Render service accepts the production Vercel origin through `FRONTEND_ORIGIN`.

## Scope and limitations

This is a prioritization and review aid, not proof that a hypothesis is true. Scores and generated variants must be checked against the linked evidence, study design, and domain expertise. Literature APIs and model providers can be unavailable or rate-limited; the client’s demonstration state is intentionally separate from a live evaluation.

## Repository map

- `backend/` — FastAPI service, agents, tools, and evaluation logic.
- `frontend/` — Next.js interface and Vercel configuration.
- `tests/` — backend test coverage.
- `render.yaml` — reproducible Render service declaration.
