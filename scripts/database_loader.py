import pandas as pd
import sqlite3
import os

RAW_FOLDER = "cleaned_data"
DB_PATH = "databases/agent_database.db"

os.makedirs(
    "databases",
    exist_ok=True
)

conn = sqlite3.connect(
    DB_PATH
)

loaded_tables = []

for root, dirs, files in os.walk(RAW_FOLDER):

    for file in files:

        if file.endswith(".csv"):

            path = os.path.join(
                root,
                file
            )

            table_name = (
                file.replace(".csv", "")
            )

            print(
                f"Loading {table_name}"
            )

            try:

                df = pd.read_csv(
                    path,
                    low_memory=False
                )

                df.to_sql(
                    table_name,
                    conn,
                    if_exists="replace",
                    index=False
                )

                loaded_tables.append(
                    table_name
                )

            except Exception as e:

                print(
                    f"Error loading {table_name}"
                )

                print(e)

conn.close()

print(
    "\n✅ Database Created"
)

print(
    f"✅ Tables Loaded: {len(loaded_tables)}"
)