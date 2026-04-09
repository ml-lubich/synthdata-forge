"""CLI entry point for SynthData Forge."""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

from synthdata_forge.crew import run_pipeline

console = Console()


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="SynthData Forge — AI-powered synthetic dataset generator",
    )
    parser.add_argument(
        "--domain",
        default="e-commerce customer churn",
        help="Target ML domain / use-case (default: e-commerce customer churn)",
    )
    parser.add_argument(
        "--columns",
        type=int,
        default=8,
        help="Number of columns in the synthetic dataset (default: 8)",
    )
    parser.add_argument(
        "--rows",
        type=int,
        default=50,
        help="Number of synthetic rows to generate (default: 50)",
    )
    parser.add_argument(
        "--model",
        default=os.getenv("MINIMAX_MODEL", "MiniMax-Text-01"),
        help="MiniMax model name (default: MiniMax-Text-01)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Path to save the final Markdown report (default: stdout)",
    )
    args = parser.parse_args()

    api_key = os.getenv("MINIMAX_API_KEY")
    if not api_key:
        console.print("[red]Error:[/red] MINIMAX_API_KEY not set. Add it to .env")
        sys.exit(1)

    console.print(
        f"[bold green]SynthData Forge[/bold green] | "
        f"domain={args.domain}  cols={args.columns}  rows={args.rows}  "
        f"model={args.model}"
    )
    console.print("---")

    report = run_pipeline(
        api_key=api_key,
        model=args.model,
        domain=args.domain,
        num_columns=args.columns,
        num_rows=args.rows,
    )

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report)
        console.print(f"\n[green]Report saved to {out_path}[/green]")
    else:
        console.print("\n")
        console.print(Markdown(report))


if __name__ == "__main__":
    main()
