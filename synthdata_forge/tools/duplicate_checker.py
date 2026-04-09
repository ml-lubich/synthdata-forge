"""CrewAI tool that checks for duplicate rows in a CSV string."""

import io

import pandas as pd
from crewai.tools import tool


@tool("check_duplicates")
def check_duplicates(csv_text: str) -> str:
    """Check a CSV dataset for duplicate rows.

    Args:
        csv_text: A CSV-formatted string with a header row.

    Returns:
        A report of the number and percentage of duplicate rows.
    """
    df = pd.read_csv(io.StringIO(csv_text))
    dup_count = df.duplicated().sum()
    total = len(df)
    pct = (dup_count / total * 100) if total > 0 else 0.0
    return (
        f"Total rows: {total}\n"
        f"Duplicate rows: {dup_count} ({pct:.1f}%)\n"
        f"Result: {'FAIL' if pct > 1.0 else 'PASS'}"
    )
