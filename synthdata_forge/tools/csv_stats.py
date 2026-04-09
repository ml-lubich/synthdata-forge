"""CrewAI tool that computes basic statistics on a CSV string."""

import io

import pandas as pd
from crewai.tools import tool


@tool("csv_statistics")
def csv_statistics(csv_text: str) -> str:
    """Compute basic descriptive statistics for a CSV dataset.

    Args:
        csv_text: A CSV-formatted string with a header row.

    Returns:
        A summary including shape, dtypes, null counts, and describe() output.
    """
    df = pd.read_csv(io.StringIO(csv_text))
    parts = [
        f"Shape: {df.shape[0]} rows x {df.shape[1]} columns",
        "",
        "Column types:",
        df.dtypes.to_string(),
        "",
        "Null counts:",
        df.isnull().sum().to_string(),
        "",
        "Descriptive statistics:",
        df.describe(include="all").to_string(),
    ]
    return "\n".join(parts)
