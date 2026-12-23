"""Data loading and cleaning utilities for the Telco Customer Churn project."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "Telco_Customer_Churn_Dataset.csv"
CLEAN_FILE = PROJECT_ROOT / "data" / "processed" / "telco_customer_churn_clean.csv"

def load_raw_data(path=RAW_FILE):
    """Read the raw CSV and normalize whitespace in text columns."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Download it from the authorized source and save it there."
        )
    df = pd.read_csv(path)
    # Remove accidental leading/trailing whitespace from string values.
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].str.strip()
    return df

def clean_data(df):
    """Return a cleaned copy; preserve original values where possible."""
    clean = df.copy()
    clean.columns = [c.strip().lower().replace(" ", "_") for c in clean.columns]

    if "customerid" in clean.columns:
        clean = clean.rename(columns={"customerid": "customer_id"})
    if "customer_id" in clean.columns:
        clean["customer_id"] = clean["customer_id"].astype("string").str.strip()

    # Convert TotalCharges safely; blank strings become NaN.
    if "totalcharges" in clean.columns:
        clean["totalcharges"] = pd.to_numeric(
            clean["totalcharges"].replace("", pd.NA), errors="coerce"
        )
    elif "total_charges" in clean.columns:
        clean["total_charges"] = pd.to_numeric(
            clean["total_charges"].replace("", pd.NA), errors="coerce"
        )

    clean = clean.drop_duplicates().reset_index(drop=True)

    total_col = "totalcharges" if "totalcharges" in clean.columns else "total_charges"
    if total_col in clean.columns and "tenure" in clean.columns:
        # In this dataset, customers with tenure 0 and blank TotalCharges
        # have not yet accumulated charges. Fill only this defensible case.
        mask = clean[total_col].isna() & (pd.to_numeric(clean["tenure"], errors="coerce") == 0)
        clean.loc[mask, total_col] = 0.0

    return clean

def save_clean_data(df, path=CLEAN_FILE):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path
