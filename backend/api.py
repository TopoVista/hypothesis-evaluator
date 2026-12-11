from __future__ import annotations

import os

from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.pipeline import run_pipeline

app = FastAPI(title="Hypothesis Evaluator API")


def _frontend_origins() -> list[str]:
    configured = os.getenv("FRONTEND_ORIGIN", "")
    origins = [origin.strip().rstrip("/") for origin in configured.split(",") if origin.strip()]
    return origins or ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_frontend_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RunRequest(BaseModel):
    hypothesis: str
    information_cutoff_year: int | None = None


@app.get("/api/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/run")
async def run(req: RunRequest) -> dict:
    state = await run_pipeline(
        req.hypothesis,
        information_cutoff_year=req.information_cutoff_year,
    )
    return jsonable_encoder(state)
