"""
Data Cleaning & Transformation
Cleans raw patient data and prepares it for analysis.
"""

import pandas as pd
import numpy as np
import os

RAW_PATH = os.path.join(os.path.dirname(__file__), "../data/sample_data.csv")
CLEAN_PATH = os.path.join(os.path.dirname(__file__), "../data/cleaned_data.csv")


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} records, {df.shape[1]} columns")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Parse dates
    df["admission_date"] = pd.to_datetime(df["admission_date"])
    df["discharge_date"] = pd.to_datetime(df["discharge_date"])

    # Derive length of stay
    df["length_of_stay"] = (df["discharge_date"] - df["admission_date"]).dt.days

    # Age groups
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 29, 49, 64, 120],
        labels=["Under 30", "30-49", "50-64", "65+"]
    )

    # Encode binary columns
    df["readmitted_flag"] = (df["readmitted"] == "Yes").astype(int)
    df["recovered_flag"] = (df["outcome"] == "Recovered").astype(int)

    # Drop duplicates
    before = len(df)
    df.drop_duplicates(subset="patient_id", inplace=True)
    print(f"Removed {before - len(df)} duplicate records")

    # Handle missing values
    df["treatment_cost"] = df["treatment_cost"].fillna(df["treatment_cost"].median())

    print(f"Cleaned dataset: {len(df)} records")
    return df


def save_data(df: pd.DataFrame, path: str):
    df.to_csv(path, index=False)
    print(f"Saved cleaned data to {path}")


if __name__ == "__main__":
    df = load_data(RAW_PATH)
    df = clean_data(df)
    save_data(df, CLEAN_PATH)
