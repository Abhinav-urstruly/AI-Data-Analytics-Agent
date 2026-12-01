import sqlite3
import pandas as pd
import json
import os

DB_PATH = "databases/agent_database.db"

profile_data = []

conn = sqlite3.connect(DB_PATH)

tables = pd.read_sql(
    """
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    """,
    conn
)

for table in tables["name"]:

    print(f"\nProfiling: {table}")

    df = pd.read_sql(
        f"SELECT * FROM {table}",
        conn
    )

    total_rows = len(df)

    for column in df.columns:

        null_count = int(
            df[column]
            .isnull()
            .sum()
        )

        unique_count = int(
            df[column]
            .nunique()
        )

        null_percent = round(
            (null_count / total_rows) * 100,
            2
        ) if total_rows > 0 else 0

        if null_percent < 30:

            status = "usable"

        elif null_percent < 70:

            status = "warning"

        else:

            status = "unusable"

        profile_data.append({

            "table": table,

            "column": column,

            "total_rows": total_rows,

            "null_count": null_count,

            "null_percent": null_percent,

            "unique_values": unique_count,

            "status": status
        })

conn.close()

os.makedirs(
    "metadata",
    exist_ok=True
)

with open(
    "metadata/data_profile.json",
    "w"
) as f:

    json.dump(
        profile_data,
        f,
        indent=4
    )

print(
    "\n✅ data_profile.json generated"
)