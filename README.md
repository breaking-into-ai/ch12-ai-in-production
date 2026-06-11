# Chapter 12 — AI in Production: Deployment, Monitoring, and Scaling

Companion code for **Breaking Into AI**, Chapter 12: production patterns for AI systems — a hardened FastAPI service with structured logging, LLM call logging, model routing for cost optimization, an exact-match + semantic cache, a multi-stage Dockerfile, and a CI pipeline with an evaluation gate.

## Setup
```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
docker build -t review-assistant .
```

## CI: Evaluation-Gated Deployment
The example workflow lives in [`ci-example/deploy.yml`](ci-example/deploy.yml). Copy it to `.github/workflows/` in your own project to enable the eval gate.
