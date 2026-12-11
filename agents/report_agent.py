
import pandas as pd
import ollama
import os

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape


def generate_report(df=None, file_path=None):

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
    if "sales" not in df.columns:
        raise ValueError(
            "This dataset does not contain a sales column."
        )

    # Convert numeric columns
    for col in ["sales", "profit"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    # Calculate metrics
    total_sales = df["sales"].sum()

    total_profit = (
        df["profit"].sum()
        if "profit" in df.columns else None
    )

    total_orders = (
        df["order_id"].nunique()
        if "order_id" in df.columns else None
    )

    top_category = "Not available"
    if "category" in df.columns:
        top_category = (
            df.groupby("category")["sales"]
            .sum().idxmax()
        )

    top_city = "Not available"
    if "city" in df.columns:
        top_city = (
            df.groupby("city")["sales"]
            .sum().idxmax()
        )

    # Create summary
    summary_parts = [
        "BUSINESS PERFORMANCE REPORT",
        f"Total Sales: ${total_sales:.2f}"
    ]

    if total_profit is not None:
        summary_parts.append(
            f"Total Profit: ${total_profit:.2f}"
        )

    if total_orders is not None:
        summary_parts.append(
            f"Total Orders: {total_orders}"
        )

    summary_parts.extend([
        f"Top Category: {top_category}",
        f"Top City: {top_city}",
        f"Total Rows: {len(df)}",
        f"Total Columns: {len(df.columns)}"
    ])

    summary = "\n".join(summary_parts)

    prompt = f"""
You are a professional business data analyst.

Analyze this business data:

{summary}

Create a professional report containing:

1. Executive Summary
2. Business Performance
3. Important Findings
4. Business Recommendations
5. Conclusion

Use simple professional English.
Only use facts supported by the data.
Do not claim business growth without comparison data.
Do not invent missing metrics.
"""

    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    report = response["message"]["content"]

    os.makedirs("reports", exist_ok=True)

    # Save TXT report
    with open(
        "reports/business_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(summary)
        file.write("\n\nAI BUSINESS ANALYSIS\n")
        file.write(report)

    # Generate PDF report
    pdf_path = "reports/business_report.pdf"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "BUSINESS PERFORMANCE REPORT",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    for line in summary.split("\n"):
        if line.strip():
            story.append(
                Paragraph(escape(line), styles["Normal"])
            )
            story.append(Spacer(1, 8))

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "AI BUSINESS ANALYSIS",
            styles["Heading1"]
        )
    )

    story.append(Spacer(1, 10))

    for line in report.split("\n"):
        if line.strip():
            story.append(
                Paragraph(escape(line), styles["Normal"])
            )
            story.append(Spacer(1, 8))

    doc.build(story)

    return summary, report, pdf_path
