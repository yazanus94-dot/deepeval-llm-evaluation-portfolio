"""Offline response validation checks for the support chatbot fallback."""

from __future__ import annotations

from support_rag import SupportChatbot, get_support_rag_config


def test_chatbot_returns_fallback_for_empty_contexts() -> None:
    chatbot = SupportChatbot()
    answer = chatbot.generate_with_contexts("Tell me something we do not cover.", contexts=[])
    assert answer.strip() == get_support_rag_config().fallback_answer


def test_chatbot_returns_answer_when_context_exists() -> None:
    chatbot = SupportChatbot()
    answer = chatbot.generate_with_contexts(
        "What is the return policy?",
        contexts=["document: Returns Policy text, source: returns"],
    )
    assert answer.strip() != get_support_rag_config().fallback_answer
    assert isinstance(answer, str)


def test_answer_validation_requires_non_empty_answer() -> None:
    chatbot = SupportChatbot()
    answer = chatbot.generate("What is the return policy for unopened items?")
    assert isinstance(answer, str)
    assert len(answer.strip()) > 0
