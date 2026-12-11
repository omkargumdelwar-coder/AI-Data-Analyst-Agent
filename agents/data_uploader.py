
import pandas as pd
import mysql.connector

# Read cleaned CSV
df = pd.read_csv("data/cleaned/Sample_Superstore_Cleaned.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Omkar@2005",
    database="ai_data_analyst"
)

cursor = connection.cursor()

# Create table automatically
columns = []

for col in df.columns:
    columns.append(f"`{col}` TEXT")

create_table = f"""
CREATE TABLE IF NOT EXISTS superstore (
    {', '.join(columns)}
)
"""

cursor.execute(create_table)

# Insert data
placeholders = ", ".join(["%s"] * len(df.columns))
column_names = ", ".join([f"`{col}`" for col in df.columns])

query = f"""
INSERT INTO superstore ({column_names})
VALUES ({placeholders})
"""

data = [
    tuple(None if pd.isna(value) else str(value) for value in row)
    for row in df.itertuples(index=False, name=None)
]

cursor.executemany(query, data)

connection.commit()

print("DATA UPLOADED SUCCESSFULLY!")
print("Total Rows Uploaded:", cursor.rowcount)

cursor.close()
connection.close()
