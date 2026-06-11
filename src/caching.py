"""Exact-match and semantic caching - the highest-leverage scaling technique."""
import hashlib

import numpy as np
from openai import OpenAI

client = OpenAI()


class ExactCache:
    def __init__(self):
        self._store: dict[str, str] = {}

    def key(self, prompt: str) -> str:
        return hashlib.sha256(prompt.encode()).hexdigest()

    def get(self, prompt: str):
        return self._store.get(self.key(prompt))

    def set(self, prompt: str, response: str):
        self._store[self.key(prompt)] = response


class SemanticCache:
    """Serve cached answers for semantically similar queries."""

    def __init__(self, threshold: float = 0.9):
        self.threshold = threshold
        self.entries: list[tuple[np.ndarray, str]] = []

    def _embed(self, text: str) -> np.ndarray:
        e = client.embeddings.create(model="text-embedding-3-small", input=text)
        return np.array(e.data[0].embedding)

    def get(self, prompt: str):
        if not self.entries:
            return None
        q = self._embed(prompt)
        sims = [float(q @ v / (np.linalg.norm(q) * np.linalg.norm(v))) for v, _ in self.entries]
        best = int(np.argmax(sims))
        return self.entries[best][1] if sims[best] >= self.threshold else None

    def set(self, prompt: str, response: str):
        self.entries.append((self._embed(prompt), response))
