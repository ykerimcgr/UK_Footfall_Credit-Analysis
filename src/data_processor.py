from __future__ import annotations

import re
from typing import Tuple

import pandas as pd


def make_footfall_tidy(footfall_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Convert raw wide-format footfall dataframe into a tidy format:

        Date | region | site_type | footfall_index
    """
    if "Date" not in footfall_raw.columns:
        raise ValueError("Expected a 'Date' column in footfall_raw.")

    value_cols = [c for c in footfall_raw.columns if c != "Date"]

    df_long = footfall_raw.melt(
        id_vars="Date",
        value_vars=value_cols,
        var_name="location",
        value_name="footfall_index",
    )

    pattern = r"^(.*) (District or Local Centre|Retail Parks|Town and City Centres)$"
    parsed = df_long["location"].str.extract(pattern)

    df_long["region"] = parsed[0]
    df_long["site_type"] = parsed[1]

    unmatched_mask = df_long["region"].isna() | df_long["site_type"].isna()
    if unmatched_mask.any():
        problematic = df_long[unmatched_mask]["location"].unique()
        raise ValueError(
            "Some location values could not be parsed into (region, site_type).\n"
            f"Examples: {problematic[:5]}"
        )

    tidy = (
        df_long
        .drop(columns=["location"])
        .sort_values(["Date", "region", "site_type"])
        .reset_index(drop=True)
    )

    tidy = tidy[['Date', 'region', 'site_type', 'footfall_index']]

    return tidy


def make_uk_town_city_index(df: pd.DataFrame) -> pd.DataFrame:

    required_cols = {"Date", "site_type", "footfall_index"}
    if not required_cols.issubset(set(df.columns)):
        raise ValueError(
            f"Footfall_df must contain columns: {required_cols}, "
            f"but has: {df.columns.tolist()}"
        )

    mask = df["site_type"] == "Town and City Centres"
    town_city = df[mask].copy()

    uk_mean = (
        town_city
        .groupby("Date", as_index=False)["footfall_index"]
        .mean()
        .rename(columns={"footfall_index": "footfall_uk_town_city_index"})
        .sort_values("Date")
        .reset_index(drop=True)
    )

    print("Displaying the First 10 rows of UK mean footfall index\n")
    display(uk_mean.head(10))

    uk_index = town_city.merge(
        uk_mean,
        on="Date",
        how="left"
    )

    return uk_index


def make_credit_clean(df: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    """
    Clean Credit data frame, compress the dates within footfall range

    df: Credit data
    df2: Footfall data

    --> Return cleaned data
    """

    credit_clean = df.rename(
        columns={
            "Week ending": "Date",
            "Weekly index": "card_spend_index",
        }
    )

    credit_clean = credit_clean.sort_values("Date").reset_index(drop=True)

    min_footfall_date = df2["Date"].min()
    max_footfall_date = df2["Date"].max()

    print( f"Footfall date range: {min_footfall_date} -> {max_footfall_date}")

    credit_cleaned = credit_clean[
        (credit_clean["Date"] >= min_footfall_date) &
        (credit_clean["Date"] <= max_footfall_date)
    ].reset_index(drop=True)

    
    return credit_cleaned
