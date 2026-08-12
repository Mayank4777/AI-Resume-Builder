import sqlite3
import pandas as pd
import os

# Database path
db_path = "instance/users.db"

# Folder to save CSVs
output_folder = "csv_exports"

os.makedirs(output_folder, exist_ok=True)

# Connect database
conn = sqlite3.connect(db_path)

# Get all table names
tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)

# Export each table
for table_name in tables['name']:
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

    csv_path = os.path.join(output_folder, f"{table_name}.csv")

    df.to_csv(csv_path, index=False)

    print(f"Exported: {table_name}")

conn.close()

print("All tables exported successfully.")