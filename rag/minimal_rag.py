"""Minimal, dependency-free RAG skeleton: keyword retrieval + pluggable LLM call.

Swap `retrieve` for a vector store (pgvector, Chroma) and `call_llm` for your provider SDK.
"""
import math
import re
from collections import Counter

DOCS = [
    "Rollbacks are done with ./scripts/deploy.sh prod <previous_sha>.",
    "On-call rotation changes every Monday at 10:00 UTC.",
    "Production database backups run nightly and are retained for 14 days.",
]


def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())


def score(query: str, doc: str) -> float:
    q, d = Counter(tokens(query)), Counter(tokens(doc))
    overlap = sum(min(q[t], d[t]) for t in q)
    return overlap / math.sqrt(len(tokens(doc)) + 1)


def retrieve(query: str, k: int = 2) -> list[str]:
    return sorted(DOCS, key=lambda d: score(query, d), reverse=True)[:k]


def build_prompt(query: str, context: list[str]) -> str:
    ctx = "\n".join(f"- {c}" for c in context)
    return (
        "Answer using ONLY the context. If the answer is not in it, say you don't know.\n"
        f"Context:\n{ctx}\n\nQuestion: {query}\nAnswer:"
    )


def call_llm(prompt: str) -> str:
    # Replace with a real LLM call (e.g., the Anthropic SDK). Echoes the prompt for demo purposes.
    return f"[LLM would receive]\n{prompt}"


if __name__ == "__main__":
    q = "How long are database backups kept?"
    print(call_llm(build_prompt(q, retrieve(q))))
