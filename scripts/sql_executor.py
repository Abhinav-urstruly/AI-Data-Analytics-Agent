import sqlite3
import pandas as pd

query = """
SELECT
    venue,
    COUNT(*) AS match_count
FROM match_info
GROUP BY venue
ORDER BY match_count DESC
LIMIT 10
"""

conn = sqlite3.connect(
    "databases/agent_database.db"
)

result = pd.read_sql(
    query,
    conn
)

print(result)

result.to_csv(
    "output/query_result.csv",
    index=False
)

conn.close()

print(
    "\n✅ query_result.csv created"
)