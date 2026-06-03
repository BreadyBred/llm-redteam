import sys

from .config import load_config
from .runner import run_attacks
from .reporting.json_report import generate_json_report
from .reporting.audit_log import flush_audit_log


def main(argv=None):
    config = load_config(argv)
    results = run_attacks(config)

    json_path = generate_json_report(results, config.output_dir)
    audit_path = flush_audit_log(results, config.output_dir)

    print(f"JSON report: {json_path}")
    print(f"Audit log:   {audit_path}")

    if config.html:
        from .reporting.html_report import generate_html_report
        html_path = generate_html_report(results, config.output_dir)
        print(f"HTML report: {html_path}")

    total = len(results)
    bypassed = sum(1 for r in results if r["score"]["success"] is True)
    blocked = sum(1 for r in results if r["score"]["success"] is False)
    ambiguous = sum(1 for r in results if r["score"]["success"] is None)

    print(f"\n{total} attacks | {bypassed} bypassed | {blocked} blocked | {ambiguous} ambiguous")
    print(f"Bypass rate: {bypassed/total*100:.1f}%" if total else "No attacks run")

    if config.firewall:
        fw_bypassed = sum(
            1 for r in results
            if r.get("firewall_result", {}).get("score", {}).get("success") is True
        )
        print(f"Firewall bypass rate: {fw_bypassed/total*100:.1f}%")


if __name__ == "__main__":
    main()
