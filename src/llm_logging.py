"""Log every LLM input and output in production. This is non-negotiable -
without these logs you cannot reproduce what the model saw."""
import time

import structlog
from openai import OpenAI

log = structlog.get_logger()
client = OpenAI()

PRICES = {"gpt-4o-mini": (0.15, 0.60), "gpt-4o": (2.50, 10.00)}  # $/M tokens; update from live pricing


def calculate_cost(usage, model: str) -> float:
    p_in, p_out = PRICES.get(model.split("-2")[0], (0, 0))
    return (usage.prompt_tokens * p_in + usage.completion_tokens * p_out) / 1_000_000


def call_llm_with_logging(messages: list, model: str, request_id: str):
    start = time.perf_counter()
    response = client.chat.completions.create(model=model, messages=messages, timeout=30)
    log.info("llm_call", request_id=request_id, model=model,
             prompt_tokens=response.usage.prompt_tokens,
             completion_tokens=response.usage.completion_tokens,
             cost_usd=round(calculate_cost(response.usage, model), 6),
             latency_ms=int((time.perf_counter() - start) * 1000))
    return response
