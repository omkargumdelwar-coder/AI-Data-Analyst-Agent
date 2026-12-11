
import ollama
import mysql.connector
import pandas as pd
import os
import re


def ask_ai(question, df=None):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="ai_data_analyst"
    )

    cursor = connection.cursor()

    try:

        # Use uploaded dataset if available
        if df is not None:

            data = df.copy()

            # Standardize column names
            data.columns = [
                re.sub(
                    r"[^a-zA-Z0-9_]",
                    "_",
                    str(col).strip().lower().replace(" ", "_")
                )
                for col in data.columns
            ]

            if len(set(data.columns)) != len(data.columns):
                raise ValueError("Duplicate column names after cleaning.")

            # Create temporary table
            cursor.execute(
                "CREATE TEMPORARY TABLE uploaded_data ("
                + ", ".join(
                    f"`{col}` " +
                    ("DECIMAL(20,6)" if pd.api.types.is_numeric_dtype(data[col])
                     else "TEXT")
                    for col in data.columns
                )
                + ")"
            )

            # Insert uploaded data
            placeholders = ", ".join(["%s"] * len(data.columns))

            columns_sql = ", ".join(
                f"`{col}`" for col in data.columns
            )

            insert_query = (
                f"INSERT INTO uploaded_data ({columns_sql}) "
                f"VALUES ({placeholders})"
            )

            rows = [
                tuple(
                    None if pd.isna(value) else value
                    for value in row
                )
                for row in data.itertuples(index=False, name=None)
            ]

            cursor.executemany(insert_query, rows)

            table_name = "uploaded_data"

        else:
            table_name = "superstore"

        # Get table columns
        cursor.execute(f"SHOW COLUMNS FROM `{table_name}`")

        table_columns = [
            row[0] for row in cursor.fetchall()
        ]

        prompt = f"""
You are an expert MySQL Data Analyst.

Database: ai_data_analyst
Table: {table_name}

Available columns:
{table_columns}

Generate one MySQL SELECT query for this question:

{question}

Return ONLY the SQL query.
Do not use markdown.
Use only the available table and columns.
"""

        response = ollama.chat(
            model="llama3.1:8b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        query = response["message"]["content"].strip()

        query = query.replace("```sql", "").replace("```", "").strip()

        query = query.rstrip(";").strip()

        # Basic SQL safety checks
        if not re.match(r"^select\b", query, re.IGNORECASE):
            raise ValueError("Only SELECT queries are allowed!")

        if ";" in query or "--" in query or "/*" in query:
            raise ValueError("Unsafe SQL query blocked!")

        if re.search(
            r"\b(insert|update|delete|drop|alter|create|truncate|"
            r"replace|grant|revoke|outfile|dumpfile|sleep)\b",
            query,
            re.IGNORECASE
        ):
            raise ValueError("Unsafe SQL query blocked!")

        cursor.execute(query)

        results = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        return query, columns, results

    finally:
        cursor.close()
        connection.close()
