
import pandas as pd
import ollama


def generate_insights(df=None, file_path=None):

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

    # Identify numeric columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    summary_parts = [
        f"Total Rows: {len(df)}",
        f"Total Columns: {len(df.columns)}"
    ]

    # Calculate sales
    if "sales" in df.columns:

        df["sales"] = pd.to_numeric(
            df["sales"], errors="coerce"
        )

        summary_parts.append(
            f"Total Sales: {df['sales'].sum():.2f}"
        )

    # Calculate profit
    if "profit" in df.columns:

        df["profit"] = pd.to_numeric(
            df["profit"], errors="coerce"
        )

        summary_parts.append(
            f"Total Profit: {df['profit'].sum():.2f}"
        )

    # Calculate orders
    if "order_id" in df.columns:

        total_orders = df["order_id"].nunique()

        summary_parts.append(
            f"Total Orders: {total_orders}"
        )

    # Top category
    if "category" in df.columns and "sales" in df.columns:

        top_category = (
            df.groupby("category")["sales"]
            .sum()
            .idxmax()
        )

        category_sales = df.groupby("category")["sales"].sum()

        summary_parts.append(
            f"Top Category: {top_category}"
       )

        summary_parts.append(
            f"Top Category Sales: {category_sales.max():.2f}"
       )
    # Top city
    if "city" in df.columns and "sales" in df.columns:

        top_city = (
            df.groupby("city")["sales"]
            .sum()
            .idxmax()
        )

        city_sales = df.groupby("city")["sales"].sum()

        summary_parts.append(
            f"Top City: {top_city}"
       )

        summary_parts.append(
            f"Top City Sales: {city_sales.max():.2f}"
        )

    # Other numeric columns
    summary_parts.append(
        f"Numeric Columns: {numeric_columns}"
    )

    summary = "\n".join(summary_parts)

    prompt = f"""
    You are a professional business data analyst.

    Analyze this dataset:

    {summary}

    Provide:

    1. Business performance analysis
    2. Important findings
    3. Three practical recommendations

    Use only the available information.
    Do not invent missing metrics.
    Do not claim growth or causes without supporting data.
    Use simple professional English.
    """

    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    insights = response["message"]["content"]

    return summary, insights
