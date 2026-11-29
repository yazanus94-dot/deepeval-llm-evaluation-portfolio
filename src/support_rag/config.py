"""Configuration for the fictional support-RAG evaluation application."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class SupportRAGConfig:
    """Runtime configuration, sourced from environment variables where possible."""

    knowledge_base_dir: str = "data/knowledge_base"
    judge_model: str = "gpt-4o-mini"
    confidence_threshold: float = 0.7
    fallback_answer: str = "I do not have the information needed to answer that question."
    top_k: int = 3

    @classmethod
    def from_env(cls) -> "SupportRAGConfig":
        return cls(
            knowledge_base_dir=os.environ.get("SUPPORT_KB_DIR") or "data/knowledge_base",
            judge_model=os.environ.get("DEEPEVAL_JUDGE_MODEL") or "gpt-4o-mini",
            confidence_threshold=float(os.environ.get("SUPPORT_CONFIDENCE_THRESHOLD") or 0.7),
            fallback_answer=(
                os.environ.get("SUPPORT_FALLBACK_ANSWER")
                or os.environ.get("SUPPORT_FALLBACK_RESPONSE")
                or "I do not have the information needed to answer that question."
            ),
            top_k=int(os.environ.get("SUPPORT_TOP_K") or 3),
        )


_CONFIG: "SupportRAGConfig | None" = None


def get_support_rag_config() -> SupportRAGConfig:
    """Return a cached configuration instance."""
    global _CONFIG
    if _CONFIG is None:
        _CONFIG = SupportRAGConfig.from_env()
    return _CONFIG
