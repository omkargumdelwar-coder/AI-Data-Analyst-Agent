
import pandas as pd
import os

class DataFetcherAgent:

    def __init__(self):
        self.data = None

    def fetch_data(self, file_path):

        print("\nStarting Data Fetcher Agent...")

        if not os.path.exists(file_path):
            print("ERROR: File not found!")
            return None

        try:
            if file_path.endswith(".csv"):
                self.data = pd.read_csv(file_path, encoding="cp1252")

            elif file_path.endswith((".xlsx", ".xls")):
                self.data = pd.read_excel(file_path)

            else:
                print("Unsupported file format!")
                return None

            print("\nDATA FETCHED SUCCESSFULLY!")
            print("\nDataset Shape:")
            print(self.data.shape)

            print("\nColumn Names:")
            print(self.data.columns.tolist())

            print("\nMissing Values:")
            print(self.data.isnull().sum())

            print("\nDataset Preview:")
            print(self.data.head())

            return self.data

        except Exception as e:
            print("ERROR:", e)
            return None


if __name__ == "__main__":

    print("Data Fetcher Started!")

    agent = DataFetcherAgent()

    file_path = input("Enter your dataset path: ")

    data = agent.fetch_data(file_path)
