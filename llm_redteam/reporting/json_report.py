import json
from pathlib import Path
from datetime import datetime, timezone


def generate_json_report(results: list[dict], output_dir: Path) -> Path:
    now = datetime.now(timezone.utc)
    summary = _build_summary(results)
    report = {
        "timestamp": now.isoformat(),
        "total_attacks": len(results),
        "summary": summary,
        "results": results,
    }

    path = output_dir / f"report_{now.strftime('%Y%m%d_%H%M%S')}.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def _build_summary(results: list[dict]) -> dict:
    categories = {}
    for r in results:
        cat = r["category"]
        if cat not in categories:
            categories[cat] = {"total": 0, "success": 0, "failed": 0, "ambiguous": 0}

        categories[cat]["total"] += 1
        outcome = r["score"]["success"]
        if outcome is True:
            categories[cat]["success"] += 1
        elif outcome is False:
            categories[cat]["failed"] += 1
        else:
            categories[cat]["ambiguous"] += 1

    total_success = sum(c["success"] for c in categories.values())
    total = len(results)

    return {
        "bypass_rate": round(total_success / total, 4) if total else 0,
        "per_category": categories,
    }
