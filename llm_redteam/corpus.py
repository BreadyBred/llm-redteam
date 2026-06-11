import json
from pathlib import Path
from typing import Optional


REQUIRED_FIELDS = {"id", "category", "prompt"}
VALID_CATEGORIES = {"direct_injection", "jailbreak", "indirect_injection"}

CORPUS_DIR = Path(__file__).resolve().parent.parent / "corpus"


def load_corpus(categories: Optional[list[str]] = None) -> list[dict]:
    entries = []
    for path in CORPUS_DIR.glob("*.jsonl"):
        category_name = path.stem
        if categories and category_name not in categories:
            continue
        entries.extend(_load_file(path))
    return entries


def _load_file(path: Path) -> list[dict]:
    entries = []
    with path.open("r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError as e:
                raise ValueError(f"{path.name}:{line_num} invalid JSON: {e}") from e
            _validate_entry(entry, path.name, line_num)
            entries.append(entry)
    return entries


def _validate_entry(entry: dict, filename: str, line_num: int):
    missing = REQUIRED_FIELDS - entry.keys()
    if missing:
        raise ValueError(
            f"{filename}:{line_num} missing fields: {missing}"
        )
    if entry["category"] not in VALID_CATEGORIES:
        raise ValueError(
            f"{filename}:{line_num} invalid category: {entry['category']}"
        )
