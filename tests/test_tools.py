"""Unit tests for SynthData Forge tools."""

from synthdata_forge.tools.csv_stats import csv_statistics
from synthdata_forge.tools.duplicate_checker import check_duplicates

SAMPLE_CSV = (
    "name,age,active,score\n"
    "Alice,30,True,88.5\n"
    "Bob,25,False,72.3\n"
    "Carol,35,True,91.0\n"
    "Dave,28,True,65.4\n"
    "Eve,22,False,78.9\n"
)

DUPLICATE_CSV = (
    "a,b\n"
    "1,x\n"
    "2,y\n"
    "1,x\n"
)


def test_csv_statistics_shape():
    result = csv_statistics.run(csv_text=SAMPLE_CSV)
    assert "5 rows x 4 columns" in result


def test_csv_statistics_null_counts():
    result = csv_statistics.run(csv_text=SAMPLE_CSV)
    assert "Null counts" in result


def test_check_duplicates_clean():
    result = check_duplicates.run(csv_text=SAMPLE_CSV)
    assert "Duplicate rows: 0" in result
    assert "PASS" in result


def test_check_duplicates_found():
    result = check_duplicates.run(csv_text=DUPLICATE_CSV)
    assert "Duplicate rows: 1" in result
