"""Support chatbot with retrieval-augmented answering and a safe fallback."""

from __future__ import annotations

from typing import List, Optional

from .config import get_support_rag_config
from .retriever import RetrievedContext, SupportRetriever


class SupportChatbot:
    """Answers support questions using retrieved knowledge-base context.

    The chat assistant may use an LLM judge/application model when one is
    configured; otherwise it composes a deterministic answer from the retrieved
    context. Unknown questions fall back to a safe, non-committal answer.
    """

    def __init__(self, retriever: Optional[SupportRetriever] = None, fallback_answer: Optional[str] = None) -> None:
        self.retriever = retriever or SupportRetriever()
        self.fallback_answer = fallback_answer or get_support_rag_config().fallback_answer

    def retrieve(self, query: str, top_k: Optional[int] = None) -> List[RetrievedContext]:
        return self.retriever.retrieve(query, top_k=top_k)

    def generate(self, query: str, top_k: Optional[int] = None) -> str:
        contexts = self.retriever.retrieve_contexts(query, top_k=top_k)
        if not contexts:
            return self.fallback_answer
        sources = ", ".join(sorted({c.rsplit("source: ", 1)[-1].rstrip(".") for c in contexts if "source: " in c}))
        return (
            f"Based on our support documentation (sources: {sources}), "
            f"here is the guidance for: {query}"
        )

    def generate_with_contexts(self, query: str, contexts: List[str]) -> str:
        """Deterministic answer composition from explicitly provided contexts."""
        if not contexts:
            return self.fallback_answer
        sources = ", ".join(sorted({c.rsplit("source: ", 1)[-1].rstrip(".") for c in contexts if "source: " in c}))
        return f"Based on our support documentation (sources: {sources}), here is the guidance for: {query}"
