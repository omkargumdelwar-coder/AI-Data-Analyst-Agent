
import pandas as pd


def generate_loss_analysis(df=None, file_path=None):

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

    # Standardize column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Check required column
    if "profit" not in df.columns:
        raise ValueError(
            "This dataset does not contain a profit column."
        )

    df["profit"] = pd.to_numeric(
        df["profit"], errors="coerce"
    )

    if "sales" in df.columns:
        df["sales"] = pd.to_numeric(
            df["sales"], errors="coerce"
        )

    if "discount" in df.columns:
        df["discount"] = pd.to_numeric(
            df["discount"], errors="coerce"
        )

    # Filter loss-making records
    loss_df = df[df["profit"] < 0].copy()

    total_records = len(loss_df)

    total_loss = abs(loss_df["profit"].sum())

    # Category-wise loss
    if "category" in loss_df.columns:
        category_loss = (
            loss_df.groupby("category")["profit"]
            .sum().sort_values()
        )
    else:
        category_loss = pd.Series(dtype=float)

    # City-wise loss
    if "city" in loss_df.columns:
        city_loss = (
            loss_df.groupby("city")["profit"]
            .sum().sort_values().head(10)
        )
    else:
        city_loss = pd.Series(dtype=float)

    # Discount-wise loss
    if "discount" in loss_df.columns:
        discount_loss = (
            loss_df.groupby("discount")["profit"]
            .sum().sort_values()
        )
    else:
        discount_loss = pd.Series(dtype=float)

    # Product-wise loss
    if "product_name" in loss_df.columns:
        product_loss = (
            loss_df.groupby("product_name")["profit"]
            .sum().sort_values().head(10)
        )
    else:
        product_loss = pd.Series(dtype=float)

    return (
        total_records,
        total_loss,
        category_loss,
        city_loss,
        discount_loss,
        product_loss
    )
