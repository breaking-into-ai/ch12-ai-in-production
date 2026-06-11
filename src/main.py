"""Production-ready FastAPI patterns: structured logging, typed errors, safety limits."""
import time

import structlog
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Code Review Assistant API")
log = structlog.get_logger()


class ContextOverflowError(Exception):
    pass


class ReviewRequest(BaseModel):
    repo: str
    pr_number: int
    max_hunks: int = 20  # safety limit on input size


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/review")
async def review_pr(req: ReviewRequest):
    start = time.perf_counter()
    try:
        report = {"pr": f"{req.repo}#{req.pr_number}", "issues": []}  # call pipeline here
        log.info("review_complete", pr=f"{req.repo}#{req.pr_number}",
                 issue_count=len(report["issues"]),
                 duration_ms=int((time.perf_counter() - start) * 1000))
        return report
    except ContextOverflowError as e:
        raise HTTPException(422, f"PR diff too large: {e}")
