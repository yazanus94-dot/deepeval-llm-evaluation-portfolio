"""Deterministic retriever for the fictional support knowledge base."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


@dataclass
class RetrievedContext:
    """A retrieved knowledge-base chunk plus its retrieval metadata."""

    content: str
    source: str
    score: float = 0.0


_STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being", "i",
    "you", "we", "they", "it", "this", "that", "these", "those", "what", "which",
    "who", "whom", "how", "when", "where", "why", "can", "could", "would", "should",
    "do", "does", "did", "have", "has", "had", "not", "no", "yes", "please", "tell",
    "about", "for", "from", "with", "and", "or", "but", "if", "then", "than", "so",
    "to", "of", "in", "on", "at", "by", "as", "out", "up", "down", "me", "my", "our",
    "your", "their", "its", "there", "here", "all", "any", "each", "more", "most",
    "other", "some", "such", "only", "own", "same", "too", "very", "just", "into",
}


def _tokenize(text: str) -> set:
    tokens = re.findall(r"[a-z0-9_]+", (text or "").lower())
    return {t for t in tokens if t not in _STOPWORDS and len(t) > 1}


class SupportRetriever:
    """Loads the synthetic knowledge base and scores documents by keyword overlap."""

    def __init__(self, knowledge_base_dir: str = "data/knowledge_base", top_k: int = 3) -> None:
        self.knowledge_base_dir = knowledge_base_dir
        self.top_k = top_k
        self._documents: List[RetrievedContext] = []
        self._load()

    def _load(self) -> None:
        root = Path(self.knowledge_base_dir)
        self._documents = []
        if not root.exists():
            return
        for path in sorted(root.glob("*.md")):
            self._documents.append(
                RetrievedContext(content=path.read_text(encoding="utf-8"), source=path.stem, score=0.0)
            )

    def retrieve(self, query: str, top_k: Optional[int] = None) -> List[RetrievedContext]:
        """Return the top_k contexts most relevant to the query."""
        k = top_k if top_k is not None else self.top_k
        query_tokens = _tokenize(query)
        scored: List[RetrievedContext] = []
        for doc in self._documents:
            overlap = len(query_tokens & _tokenize(doc.content))
            scored.append(RetrievedContext(content=doc.content, source=doc.source, score=float(overlap)))
        scored.sort(key=lambda d: (-d.score, d.source))
        return scored[:k]

    def retrieve_contexts(self, query: str, top_k: Optional[int] = None) -> List[str]:
        """Return contexts in DeepEval-friendly 'source: content' form."""
        contexts: List[str] = []
        for doc in self.retrieve(query, top_k=top_k):
            contexts.append(f"document: {doc.content}, source: {doc.source}")
        return contexts
