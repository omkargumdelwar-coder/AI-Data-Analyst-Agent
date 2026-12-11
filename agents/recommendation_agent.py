
import pandas as pd
import ollama
import os


def generate_recommendations(df=None, file_path=None):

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

    # Convert numeric columns
    for col in ["sales", "profit", "discount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    # Filter loss-making records
    loss_df = df[df["profit"] < 0].copy()

    total_loss = abs(loss_df["profit"].sum())

    # Category-wise loss
    if "category" in loss_df.columns:
        category_loss = (
            loss_df.groupby("category")["profit"]
            .sum().sort_values()
        )
    else:
        category_loss = "Not available"

    # City-wise loss
    if "city" in loss_df.columns:
        city_loss = (
            loss_df.groupby("city")["profit"]
            .sum().sort_values().head(5)
        )
    else:
        city_loss = "Not available"

    # Discount-wise loss
    if "discount" in loss_df.columns:
        discount_loss = (
            loss_df.groupby("discount")["profit"]
            .sum().sort_values()
        )
    else:
        discount_loss = "Not available"

    # Product-wise loss
    if "product_name" in loss_df.columns:
        product_loss = (
            loss_df.groupby("product_name")["profit"]
            .sum().sort_values().head(5)
        )
    else:
        product_loss = "Not available"

    summary = f"""
BUSINESS LOSS ANALYSIS

Total Loss-Making Records: {len(loss_df)}
Total Loss Amount: ${total_loss:.2f}

CATEGORY-WISE LOSS:
{category_loss}

TOP 5 LOSS-MAKING CITIES:
{city_loss}

DISCOUNT-WISE LOSS:
{discount_loss}

TOP 5 LOSS-MAKING PRODUCTS:
{product_loss}
"""

    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "user",
                "content": f"""
You are a professional business analyst.

Analyze this report:
{summary}

Generate:
1. Main business problems
2. Category-wise recommendations
3. Discount strategy recommendations
4. City-wise recommendations
5. Product-level recommendations
6. Five practical actions to reduce losses

Use only facts supported by data.
Do not claim discounts caused losses.
Distinguish observations from possible explanations.
Use simple professional English.
"""
            }
        ]
    )

    recommendations = response["message"]["content"]

    os.makedirs("reports", exist_ok=True)

    with open(
        "reports/business_recommendations.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(summary)
        file.write("\n\nAI BUSINESS RECOMMENDATIONS\n")
        file.write(recommendations)

    return summary, recommendations
