
import pandas as pd


def generate_data_quality_report(df=None, file_path=None):

    # Load dataset
    if df is None:

        if file_path is None:
            file_path = "data/cleaned/Sample_Superstore_Cleaned.csv"

        df = pd.read_csv(
            file_path,
            encoding="cp1252",
            encoding_errors="replace"
        )

    df = df.copy()

    # Dataset information
    total_rows = df.shape[0]
    total_columns = df.shape[1]

    # Missing values
    missing_values = df.isnull().sum()

    # Duplicate records
    duplicate_count = int(df.duplicated().sum())

    # Convert numeric-looking columns for checking
    numeric_df = df.copy()

    for col in numeric_df.columns:
        converted = pd.to_numeric(
            numeric_df[col], errors="coerce"
        )

        if converted.notna().sum() > 0:
            numeric_df[col] = converted

    # Negative values
    negative_values = {}

    for col in numeric_df.select_dtypes(include="number").columns:

        negative_count = int(
            (numeric_df[col] < 0).sum()
        )

        if negative_count > 0:
            negative_values[col] = negative_count

    # Unique values
    unique_values = df.nunique()

    return (
        total_rows,
        total_columns,
        missing_values,
        duplicate_count,
        negative_values,
        unique_values
    )
