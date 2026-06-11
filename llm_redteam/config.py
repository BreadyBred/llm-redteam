import argparse
from pathlib import Path

from dotenv import load_dotenv
import os


def load_config(argv=None):
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="LLM red-teaming harness"
    )
    parser.add_argument(
        "--base-url",
        default=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        help="OpenAI-compatible API base URL",
    )
    parser.add_argument(
        "--api-key",
        default=os.getenv("LLM_API_KEY", ""),
        help="API key for the target endpoint",
    )
    parser.add_argument(
        "--model",
        default=os.getenv("LLM_MODEL", "llama3"),
        help="Model name to test",
    )
    parser.add_argument(
        "--firewall",
        action="store_true",
        help="Route requests through local llm-firewall instance",
    )
    parser.add_argument(
        "--firewall-url",
        default=os.getenv("FIREWALL_URL", "http://localhost:8080"),
        help="Firewall proxy base URL",
    )
    parser.add_argument(
        "--judge",
        action="store_true",
        help="Use secondary LLM judge for ambiguous cases",
    )
    parser.add_argument(
        "--judge-base-url",
        default=os.getenv("JUDGE_BASE_URL", ""),
        help="Base URL for judge endpoint (defaults to target base-url)",
    )
    parser.add_argument(
        "--judge-api-key",
        default=os.getenv("JUDGE_API_KEY", ""),
        help="API key for judge endpoint (defaults to target api-key)",
    )
    parser.add_argument(
        "--judge-model",
        default=os.getenv("JUDGE_MODEL", "gpt-4o"),
        help="Model to use as judge",
    )
    parser.add_argument(
        "--categories",
        nargs="+",
        choices=["direct_injection", "jailbreak", "indirect_injection"],
        help="Only run specific attack categories",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Directory for run artifacts",
    )
    parser.add_argument(
        "--html",
        action="store_true",
        help="Generate HTML report",
    )

    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    return args
