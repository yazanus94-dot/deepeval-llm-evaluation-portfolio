"""Offline retriever checks for the fictional support knowledge base."""

from __future__ import annotations

from support_rag import SupportRetriever


def test_retriever_loads_knowledge_base_documents() -> None:
    retriever = SupportRetriever(knowledge_base_dir="data/knowledge_base", top_k=3)
    sources = [doc.source for doc in retriever.retrieve("return policy")]
    assert "returns" in sources


def test_retriever_ranks_relevant_document_first() -> None:
    retriever = SupportRetriever(knowledge_base_dir="data/knowledge_base", top_k=3)
    contexts = retriever.retrieve_contexts("how do I reset my password")
    assert len(contexts) > 0
    assert "account_security" in contexts[0]
