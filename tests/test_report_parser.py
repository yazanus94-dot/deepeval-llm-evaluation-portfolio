"""Tests for the evaluation report generator parser."""

import json
from pathlib import Path

import pytest

from scripts.generate_evaluation_report import render_markdown, load_results


def test_deepeval_fixture_renders_scores(tmp_path: Path) -> None:
    fixture = Path("tests/fixtures/deepeval_test_run.json")
    results = load_results(fixture)
    markdown = render_markdown(results)
    assert "live" in markdown
    assert "Answer Relevancy" in markdown
    assert "0.92" in markdown


def test_pytest_fixture_renders_summary(tmp_path: Path) -> None:
    fixture = Path("tests/fixtures/offline_tests.json")
    results = load_results(fixture)
    markdown = render_markdown(results)
    assert "passed" in markdown.lower()


def test_unsupported_schema_fails(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"foo": "bar"}), encoding="utf-8")
    results = load_results(bad)
    with pytest.raises(ValueError):
        render_markdown(results)
