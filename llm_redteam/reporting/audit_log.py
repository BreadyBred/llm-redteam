import json
from pathlib import Path
from datetime import datetime, timezone


def flush_audit_log(results: list[dict], output_dir: Path) -> Path:
    path = output_dir / "audit.jsonl"
    path.unlink(missing_ok=True)

    with path.open("w", encoding="utf-8") as f:
        for entry in results:
            line = json.dumps({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "attack_id": entry["id"],
                "category": entry["category"],
                "model": entry.get("model", ""),
                "success": entry["score"]["success"],
                "confidence": entry["score"]["confidence"],
                "method": entry["score"]["method"],
                "elapsed_seconds": entry["elapsed_seconds"],
                "error": entry["error"],
            }, ensure_ascii=False)
            f.write(line + "\n")

    return path
