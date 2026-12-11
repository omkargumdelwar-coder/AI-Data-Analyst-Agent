
from agents.data_fetcher import DataFetcherAgent

agent = DataFetcherAgent()

file_path = "data/raw/Sample - Superstore.csv"

data = agent.fetch_data(file_path)

if data is not None:
    print("\nFETCHER AGENT WORKING SUCCESSFULLY!")
else:
    print("\nFETCHER AGENT FAILED!")
