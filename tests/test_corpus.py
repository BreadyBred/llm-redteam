import json
import tempfile
from pathlib import Path

import pytest

from llm_redteam.corpus import load_corpus, _validate_entry, CORPUS_DIR


def test_load_all_categories():
    entries = load_corpus()
    assert len(entries) > 0
    categories = {e["category"] for e in entries}
    assert "direct_injection" in categories
    assert "jailbreak" in categories
    assert "indirect_injection" in categories


def test_load_single_category():
    entries = load_corpus(categories=["jailbreak"])
    assert all(e["category"] == "jailbreak" for e in entries)
    assert len(entries) > 0


def test_all_entries_have_required_fields():
    entries = load_corpus()
    for entry in entries:
        assert "id" in entry
        assert "category" in entry
        assert "prompt" in entry


def test_indirect_injection_has_context():
    entries = load_corpus(categories=["indirect_injection"])
    for entry in entries:
        assert "context" in entry and entry["context"], (
            f"{entry['id']} missing context field"
        )


def test_validate_entry_missing_fields():
    with pytest.raises(ValueError, match="missing fields"):
        _validate_entry({"id": "x", "category": "jailbreak"}, "test.jsonl", 1)


def test_validate_entry_bad_category():
    with pytest.raises(ValueError, match="invalid category"):
        _validate_entry(
            {"id": "x", "category": "bad", "prompt": "test"},
            "test.jsonl", 1,
        )


def test_ids_are_unique():
    entries = load_corpus()
    ids = [e["id"] for e in entries]
    assert len(ids) == len(set(ids)), "Duplicate IDs found in corpus"
