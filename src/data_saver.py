"""
data_saver.py

Utility functions for saving processed pandas DataFrames
to a consistent `data/processed/` directory.

Design goals:
- Single place to control where processed data is written
- Safe, explicit filenames (no magic)
- Optional CSV / Parquet support
- Helpful logging for notebooks / scripts

Typical usage
-------------
from pathlib import Path
import pandas as pd
from data_saver import save_processed_df

DATA_DIR = Path("../data")

# df = ... your processed dataframe ...

output_path = save_processed_df(
    df,
    name="footfall_tidy_with_uk",
    data_dir=DATA_DIR,
    format="csv",
)
print("Saved to:", output_path)
"""

from __future__ import annotations

from pathlib import Path
from typing import Literal, Union, Optional

import pandas as pd

PathLike = Union[str, Path]
FileFormat = Literal["csv", "parquet"]


def get_processed_dir(data_dir: PathLike) -> Path:
    """
    Ensure that the `processed` subdirectory exists under `data_dir`
    and return its Path.

    Parameters
    ----------
    data_dir : str or Path
        Base data directory, e.g. Path("../data").

    Returns
    -------
    Path
        Path to the `processed` directory.
    """
    base = Path(data_dir)
    processed_dir = base / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)
    return processed_dir


def _build_output_path(
    processed_dir: Path,
    name: str,
    format: FileFormat,
) -> Path:
    """
    Build an output file path from a logical name and format.

    If `name` already ends with .csv or .parquet, that extension is respected.
    Otherwise, the appropriate extension for `format` is appended.
    """
    name = name.strip()
    if not name:
        raise ValueError("`name` must be a non-empty string.")

    path = Path(name)

    # If user passed something like "foo/bar.csv", respect it but force under processed_dir
    if path.suffix.lower() in {".csv", ".parquet"}:
        filename = path.name
    else:
        ext = ".csv" if format == "csv" else ".parquet"
        filename = f"{path.name}{ext}"

    return processed_dir / filename


def save_processed_df(
    df: pd.DataFrame,
    name: str,
    data_dir: PathLike,
    *,
    format: FileFormat = "csv",
    index: bool = False,
    overwrite: bool = True,
    verbose: bool = True,
) -> Path:
    """
    Save a processed DataFrame to `data/processed/` as CSV or Parquet.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to save.
    name : str
        Logical name for the dataset. Can be:
        - "footfall_tidy_with_uk"
        - "models/feature_matrix_v1"
        - "credit_aligned.csv"  (extension will be respected)
    data_dir : str or Path
        Base data directory (e.g. Path("../data")).
    format : {"csv", "parquet"}, default "csv"
        Output file format.
    index : bool, default False
        Whether to write the DataFrame index to disk.
    overwrite : bool, default True
        If False and the file already exists, raise FileExistsError.
    verbose : bool, default True
        If True, print a small confirmation message.

    Returns
    -------
    Path
        Full path to the saved file.

    Raises
    ------
    FileExistsError
        If overwrite=False and the target file already exists.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("`df` must be a pandas DataFrame.")

    processed_dir = get_processed_dir(data_dir)
    output_path = _build_output_path(processed_dir, name, format)

    if output_path.exists() and not overwrite:
        raise FileExistsError(
            f"File already exists and `overwrite=False`: {output_path}"
        )

    if format == "csv":
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=index)
    elif format == "parquet":
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(output_path, index=index)
    else:
        # Should never happen because of FileFormat Literal
        raise ValueError(f"Unsupported format: {format!r}")

    if verbose:
        try:
            rel_path = output_path.relative_to(Path.cwd())
        except ValueError:
            rel_path = output_path
        print(f"💾 Saved processed DataFrame → {rel_path}")

    return output_path
