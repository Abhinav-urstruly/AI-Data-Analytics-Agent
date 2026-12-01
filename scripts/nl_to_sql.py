import sqlite3
import pandas as pd

question = input(
    "\n🤖 Ask a Question: "
).lower()

query = None

# ==========================
# Venue Analysis
# ==========================

if (
    "venue" in question
    and "matches" in question
):

    query = """
    SELECT
        venue,
        COUNT(*) AS match_count
    FROM match_info
    GROUP BY venue
    ORDER BY match_count DESC
    LIMIT 10
    """

# ==========================
# Total Runs
# ==========================

elif (
    "most runs" in question
    or "top batsman" in question
):

    query = """
    SELECT
        striker,
        SUM(runs_off_bat) AS total_runs
    FROM ball_by_ball
    GROUP BY striker
    ORDER BY total_runs DESC
    LIMIT 10
    """

else:

    print(
        "\n❌ I don't know how to answer that yet."
    )

    exit()

conn = sqlite3.connect(
    "databases/agent_database.db"
)

result = pd.read_sql(
    query,
    conn
)

print("\n✅ Answer:\n")

print(result)

result.to_csv(
    "output/query_result.csv",
    index=False
)

conn.close()

print(
    "\n✅ query_result.csv generated"
)