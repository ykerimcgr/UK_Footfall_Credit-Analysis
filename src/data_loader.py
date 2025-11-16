"""
data_loader.py

Utility functions to load raw ONS retail footfall data
and UK credit/debit card spending data in a robust way.

- Automatically finds the latest Excel file by prefix
- Automatically finds the correct sheet by keyword matching
- Applies correct header row offsets
- Parses date columns into pandas datetime

Intended usage:
    from data_loader import load_footfall_raw, load_credit_spending_raw

    footfall_df = load_footfall_raw(data_dir=Path("../data"))
    credit_df = load_credit_spending_raw(data_dir=Path("../data"))
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

import pandas as pd


# -------------------------------------------------------------------
# Internal helpers
# -------------------------------------------------------------------


def _find_latest_excel(data_dir: Path, prefix: str) -> Path:
    """
    Find the latest Excel file in `data_dir` whose name starts with `prefix`.

    Example:
        prefix="ukretailfootfall"
        matches: ukretailfootfalldataset131125.xlsx, ukretailfootfalldataset101024.xlsx
        returns: lexicographically last file (usually the most recent download)
    """
    candidates = sorted(data_dir.glob(f"{prefix}*.xlsx"))
    if not candidates:
        raise FileNotFoundError(
            f"No Excel files found in {data_dir} with prefix '{prefix}'. "
            f"Expected something like '{prefix}YYYYMMDD.xlsx'."
        )
        
    return candidates[-1]


def _find_sheet_name(xls: pd.ExcelFile, keywords: Iterable[str]) -> str:
    """
    Find the name of the first sheet whose name contains *all* of the given keywords
    (case-insensitive).

    Example:
        sheet_names: ["1. Summary", "3.Weekly by region and site"]
        keywords: ["weekly", "region"]
        -> returns "3.Weekly by region and site"
    """
    for name in xls.sheet_names:
        lower = name.lower()
        if all(k.lower() in lower for k in keywords):
            return name

    raise ValueError(
        f"Could not find a sheet in {xls.io} matching keywords: {list(keywords)}. "
        f"Available sheets: {xls.sheet_names}"
    )


# -------------------------------------------------------------------
# Public loaders
# -------------------------------------------------------------------


def load_footfall_raw(
    data_dir: Path,
    *,
    file_prefix: str = "ukretailfootfall",
    sheet_keywords: Optional[Iterable[str]] = None,
    header_row: int = 4,
) -> pd.DataFrame:
    """
    Load the raw ONS UK retail footfall dataset.

    Parameters
    ----------
    data_dir : Path
        Directory where the Excel file is stored.
    file_prefix : str, optional
        File prefix to search for. Default assumes files like:
        'ukretailfootfalldataset131125.xlsx'
    sheet_keywords : Iterable[str], optional
        Keywords used to identify the correct sheet. If None, defaults to
        ['weekly', 'region', 'site'].
    header_row : int, optional
        Row index (0-based) for the header line in the sheet. Default: 4,
        because first 4 rows are metadata.

    Returns
    -------
    pd.DataFrame
        Raw footfall DataFrame as read from Excel, with 'Date' parsed as datetime.
    """
    data_dir = Path(data_dir)
    excel_path = _find_latest_excel(data_dir, prefix=file_prefix)

    xls = pd.ExcelFile(excel_path)

    if sheet_keywords is None:
        sheet_keywords = ["weekly", "region", "site"]

    sheet_name = _find_sheet_name(xls, sheet_keywords)

    df = pd.read_excel(
        xls,
        sheet_name=sheet_name,
        header=header_row,
        parse_dates=["Date"],
    )

    # Basic sanity check
    if "Date" not in df.columns:
        raise ValueError(
            f"'Date' column not found in footfall sheet '{sheet_name}' "
            f"from file {excel_path}. Columns: {list(df.columns)}"
        )

    return df


def load_credit_spending_raw(
    data_dir: Path,
    *,
    file_prefix: str = "ukcreditanddebitpayments",
    sheet_keywords: Optional[Iterable[str]] = None,
    header_row: int = 5,
) -> pd.DataFrame:
    """
    Load the raw UK credit/debit card spending dataset.

    Parameters
    ----------
    data_dir : Path
        Directory where the Excel file is stored.
    file_prefix : str, optional
        File prefix to search for. Default assumes files like:
        'ukcreditanddebitpaymentsdataset051224.xlsx'
    sheet_keywords : Iterable[str], optional
        Keywords used to identify the correct sheet. If None, defaults to
        ['table', 'weekly'].
    header_row : int, optional
        Row index (0-based) for the header line in the sheet. Default: 5,
        because first 5 rows are metadata.

    Returns
    -------
    pd.DataFrame
        Raw credit/debit card spending DataFrame, with 'Week ending' parsed as datetime.
    """
    data_dir = Path(data_dir)
    excel_path = _find_latest_excel(data_dir, prefix=file_prefix)

    xls = pd.ExcelFile(excel_path)

    if sheet_keywords is None:
        sheet_keywords = ["table", "weekly"]

    sheet_name = _find_sheet_name(xls, sheet_keywords)

    df = pd.read_excel(
        xls,
        sheet_name=sheet_name,
        header=header_row,
        parse_dates=["Week ending"],
    )

    # Basic sanity check
    if "Week ending" not in df.columns:
        raise ValueError(
            f"'Week ending' column not found in credit sheet '{sheet_name}' "
            f"from file {excel_path}. Columns: {list(df.columns)}"
        )

    return df
