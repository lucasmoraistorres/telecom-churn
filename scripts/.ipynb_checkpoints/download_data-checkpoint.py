"""Download or validate the Telco Customer Churn dataset."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.preprocessing import find_raw_dataset, load_telco_data  # noqa: E402
from src.utils import RAW_DATA_DIR, print_section  # noqa: E402


def main() -> None:
    """Ensure a raw Telco churn CSV is available in data/raw."""

    print_section("Telco Customer Churn - Data Setup")
    existing = find_raw_dataset(RAW_DATA_DIR)
    if existing:
        print(f"Dataset already found: {existing}")
        return

    print("No local dataset found. Trying KaggleHub download...")
    df = load_telco_data(RAW_DATA_DIR, auto_download=True)
    downloaded = find_raw_dataset(RAW_DATA_DIR)
    print(f"Dataset ready: {downloaded}")
    print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]:,}")


if __name__ == "__main__":
    main()

