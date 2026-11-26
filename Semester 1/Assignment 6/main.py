import os
import pandas as pd


def load_dataset(file_path: str) -> pd.DataFrame:
    """Load a .csv, .xls, or .xlsx file into a Pandas DataFrame."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".csv":
        return pd.read_csv(file_path)
    elif ext in (".xls", ".xlsx"):
        # Note: reading legacy .xls files may require `xlrd` installed (`pip install xlrd`)
        return pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file format '{ext}'. Please provide a .csv or .xls/.xlsx file.")


def inspect_data(df: pd.DataFrame, label: str) -> None:
    """Print basic dataset shape, missing counts, and duplicate counts."""
    print(f"\n--- {label} ---")
    print(f"Shape (rows, columns): {df.shape}")
    print("Missing values per column:\n", df.isna().sum()[df.isna().sum() > 0])
    print(f"Duplicate rows count: {df.duplicated().sum()}")


def preprocess_dataset(file_path: str, output_path: str = "cleaned_dataset.csv") -> pd.DataFrame:
    # 1. Load dataset
    df = load_dataset(file_path)
    inspect_data(df, "Initial Dataset")

    # Standardize column names (strip extra spaces) for safer access
    df.columns = df.columns.str.strip()

    # ---------------------------------------------------------
    # Objective 2: Handle missing values using dropna() and fillna()
    # ---------------------------------------------------------
    # Drop rows where ALL values are missing
    df = df.dropna(how="all")

    # Optional: Drop rows missing critical identifier columns (uncomment & adjust column name)
    # df = df.dropna(subset=["id"])

    # Fill missing numeric values with column median, and categorical/text values with "Unknown"
    numeric_cols = df.select_dtypes(include=["number"]).columns
    categorical_cols = df.select_dtypes(include=["object", "string", "category"]).columns

    for col in numeric_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    for col in categorical_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna("Unknown")

    inspect_data(df, "After Handling Missing Values (dropna / fillna)")

    # ---------------------------------------------------------
    # Objective 3: Remove duplicates and irrelevant records using duplicated() and drop()
    # ---------------------------------------------------------
    # Inspect duplicate rows before removing
    duplicates = df[df.duplicated(keep="first")]
    if not duplicates.empty:
        print(f"\nRemoving {len(duplicates)} duplicate row(s)...")
        df = df.drop(index=duplicates.index)
        # Alternative one-liner: df = df.drop_duplicates(keep="first")

    # Drop irrelevant columns if present (replace with columns that don't add analytical value)
    irrelevant_cols = ["temp_notes", "unused_col", "Unnamed: 0"]
    cols_to_drop = [c for c in irrelevant_cols if c in df.columns]
    if cols_to_drop:
        df = df.drop(columns=cols_to_drop)
        print(f"Dropped irrelevant columns: {cols_to_drop}")

    # Drop irrelevant rows by index/label or condition using drop()
    # Example: remove rows where a status column is marked "Test" or "Invalid"
    if "status" in df.columns:
        irrelevant_rows = df[df["status"].astype(str).str.lower().isin(["test", "invalid"])].index
        if len(irrelevant_rows) > 0:
            df = df.drop(index=irrelevant_rows)
            print(f"Dropped {len(irrelevant_rows)} irrelevant 'status' row(s).")

    # Reset index cleanly after dropping rows
    df = df.reset_index(drop=True)
    inspect_data(df, "After Duplicate & Irrelevant Record Removal (duplicated / drop)")

    # ---------------------------------------------------------
    # Objective 4: Data selection and filtering using loc[]
    # ---------------------------------------------------------
    # Example 1: Select specific rows and columns by label using .loc[row_indexer, col_indexer]
    if len(df) >= 5 and len(df.columns) >= 2:
        sample_subset = df.loc[0:4, df.columns[:2]]
        print("\nFirst 5 rows & first 2 columns via .loc[]:\n", sample_subset)

    # Example 2: Filter rows based on a condition and select specific columns via .loc[]
    filtered_df = df.copy()
    if len(numeric_cols) > 0:
        target_num_col = numeric_cols[0]
        # Keep rows where the first numeric column is greater than or equal to its median
        median_val = filtered_df[target_num_col].median()
        filtered_df = df.loc[df[target_num_col] >= median_val, :]
        print(f"\nFiltered rows where '{target_num_col}' >= {median_val}: {len(filtered_df)} rows remaining.")

    # Save cleaned output
    out_ext = os.path.splitext(output_path)[1].lower()
    if out_ext in (".xls", ".xlsx"):
        filtered_df.to_excel(output_path, index=False)
    else:
        filtered_df.to_csv(output_path, index=False)

    print(f"\nPreprocessed dataset saved to '{output_path}'. Final shape: {filtered_df.shape}")
    return filtered_df


if __name__ == "__main__":
    # Replace with your actual .csv or .xls/.xlsx file path
    input_file = "sample_data.csv"
    if os.path.exists(input_file):
        cleaned = preprocess_dataset(input_file, "cleaned_output.csv")
        print("\nPreview of cleaned data:\n", cleaned.head())
    else:
        print(f"Please place a file at '{input_file}' or update `input_file` in __main__.")