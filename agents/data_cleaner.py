
import pandas as pd
import os


class DataCleanerAgent:

    def clean_data(self, file_path):

        df = pd.read_csv(
            file_path,
            encoding="cp1252",
            encoding_errors="replace"
        )

        original_rows = len(df)

        # Remove duplicates
        df = df.drop_duplicates()

        # Clean column names
        df.columns = (
            df.columns.str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # Handle missing values
        for col in df.columns:

            if pd.api.types.is_numeric_dtype(df[col]):

                median_value = df[col].median()
                df[col] = df[col].fillna(median_value)

            else:
                df[col] = df[col].fillna("Unknown")

        # Save cleaned dataset
        os.makedirs("data/cleaned", exist_ok=True)

        output_path = "data/cleaned/Sample_Superstore_Cleaned.csv"

        df.to_csv(output_path, index=False)

        return df, original_rows, len(df), output_path


def clean_uploaded_dataset(file_path):

    agent = DataCleanerAgent()

    return agent.clean_data(file_path)


if __name__ == "__main__":

    agent = DataCleanerAgent()

    df, original_rows, final_rows, output_path = agent.clean_data(
        "data/raw/Sample - Superstore.csv"
    )

    print("DATA CLEANED SUCCESSFULLY!")
    print("Original Rows:", original_rows)
    print("Final Rows:", final_rows)
    print("Saved:", output_path)
