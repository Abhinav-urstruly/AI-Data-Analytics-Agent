import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "databases/agent_database.db"
)

query = """
SELECT name
FROM sqlite_master
WHERE type='table'
"""

tables = pd.read_sql(
    query,
    conn
)

print("\nDATABASE TABLES:\n")

print(tables)

conn.close()