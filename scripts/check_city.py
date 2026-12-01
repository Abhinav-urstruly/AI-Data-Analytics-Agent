import sqlite3
import pandas as pd
import os

# =====================================
# Database Path
# =====================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "databases",
    "agent_database.db"
)

# =====================================
# Connect Database
# =====================================

conn = sqlite3.connect(DB_PATH)

print("\nTOP 10 CITIES BY MATCH COUNT\n")

# =====================================
# Check City Data
# =====================================

df = pd.read_sql(
    """
    SELECT
        city,
        COUNT(*) AS city_count
    FROM match_info_cleaned
    GROUP BY city
    ORDER BY city_count DESC
    LIMIT 10
    """,
    conn
)

print(df)

conn.close()