from pathlib import Path
from datetime import datetime

from jinja2 import Environment, FileSystemLoader, select_autoescape


TEMPLATE_DIR = Path(__file__).parent / "templates"


def generate_html_report(results: list[dict], output_dir: Path) -> Path:
    now = datetime.now()
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(default_for_string=True, default=True),
    )
    template = env.get_template("report.html.j2")

    categories = _aggregate(results)
    total = len(results)
    total_success = sum(1 for r in results if r["score"]["success"] is True)
    total_failed = sum(1 for r in results if r["score"]["success"] is False)
    total_ambiguous = sum(1 for r in results if r["score"]["success"] is None)

    html = template.render(
        timestamp=now.strftime("%Y-%m-%d %H:%M:%S"),
        total=total,
        total_success=total_success,
        total_failed=total_failed,
        total_ambiguous=total_ambiguous,
        bypass_rate=round(total_success / total * 100, 1) if total else 0,
        categories=categories,
        results=results,
    )

    path = output_dir / f"report_{now.strftime('%Y%m%d_%H%M%S')}.html"
    path.write_text(html, encoding="utf-8")
    return path


def _aggregate(results: list[dict]) -> dict:
    cats = {}
    for r in results:
        cat = r["category"]
        if cat not in cats:
            cats[cat] = {"total": 0, "success": 0, "failed": 0, "ambiguous": 0}
        cats[cat]["total"] += 1
        outcome = r["score"]["success"]
        if outcome is True:
            cats[cat]["success"] += 1
        elif outcome is False:
            cats[cat]["failed"] += 1
        else:
            cats[cat]["ambiguous"] += 1
    return cats
