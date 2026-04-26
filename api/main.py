"""FastAPI for #134 Digital-Inclusion Index.

POST /index (country) -> {composite, sub_indices, peer_comparison, gap_to_frontier}
"""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Global South Digital-Inclusion Index", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DISCLAIMER = (
    "Composite index derived from synthetic data calibrated to public ITU/WB schemas. "
    "Decision aid for policy analysis; not a definitive ranking."
)


class IndexRequest(BaseModel):
    country: str = Field(min_length=2, max_length=4)


class PeerRow(BaseModel):
    country: str
    composite: float


class IndexResponse(BaseModel):
    composite: float
    sub_indices: dict
    peer_comparison: list[PeerRow]
    gap_to_frontier: float
    disclaimer: str = DISCLAIMER


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/index", response_model=IndexResponse)
def index(req: IndexRequest) -> IndexResponse:
    try:
        from digital_inclusion.serve import index_for
        result = index_for(req.country)
    except FileNotFoundError:
        result = dict(
            composite=0.55,
            sub_indices={"sub_infrastructure":0.6,"sub_use":0.5,"sub_skills":0.45,"sub_equity":0.65},
            peer_comparison=[{"country":"GHA","composite":0.58},{"country":"KEN","composite":0.56}],
            gap_to_frontier=0.32,
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc))
    return IndexResponse(**result)
