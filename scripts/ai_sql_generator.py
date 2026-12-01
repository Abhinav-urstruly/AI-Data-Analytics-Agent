from google import genai
from gemini_config import API_KEY

import sqlite3
import pandas as pd
import json
import os
import re

from datetime import datetime

from sql_validator import validate_sql

# =====================================
# Gemini Client
# =====================================

client = genai.Client(
    api_key=API_KEY
)

# =====================================
# Load Metadata
# =====================================

with open(
    "metadata/data_model.json",
    "r"
) as f:

    data_model = json.load(f)

with open(
    "metadata/business_dictionary.json",
    "r"
) as f:

    business_dictionary = json.load(f)

with open(
    "metadata/join_plan.json",
    "r"
) as f:

    join_plan = json.load(f)

# =====================================
# Metadata Context
# =====================================

metadata_context = f"""

DATA MODEL:

{json.dumps(data_model, indent=2)}

BUSINESS DICTIONARY:

{json.dumps(business_dictionary, indent=2)}

JOIN PLAN:

{json.dumps(join_plan, indent=2)}

IMPORTANT NOTES:

1. ball_by_ball.striker contains player names.

2. ball_by_ball.bowler contains player names.

3. ball_by_ball.non_striker contains player names.

4. Do NOT join striker or bowler
   with people.identifier.

5. Use striker directly when
   calculating batting statistics.

6. Use bowler directly when
   calculating bowling statistics.

"""

# =====================================
# User Question
# =====================================

question = input(
    "\n🤖 Ask a Question: "
)

# =====================================
# Prompt
# =====================================

PROMPT = f"""
You are an expert SQLite SQL Generator.

Context:

{metadata_context}

Database Schema:

Preferred Tables (Use These First)

TABLE ball_by_ball_cleaned

Columns:
match_id,
striker,
non_striker,
bowler,
runs_off_bat,
extras,
wicket_type,
player_dismissed

TABLE match_info_cleaned

Columns:
match_id,
team1,
team2,
winner,
venue,
city,
season,
match_type

TABLE match_players_cleaned

Columns:
match_id,
person_name,
identifier,
team,
role

TABLE people_cleaned

Columns:
identifier,
name

Important Relationships:

1. ball_by_ball_cleaned.striker contains player names.

2. ball_by_ball_cleaned.bowler contains player names.

3. Use cleaned tables whenever possible.

Rules:

1. Generate ONLY SQLite SQL.

2. No markdown.

3. No explanations.

4. Use cleaned tables first.

5. Output only SQL.

6. Use LIMIT 10 where appropriate.

Question:

{question}
"""

# =====================================
# Gemini Model Fallback
# =====================================

models = [

    "models/gemini-3.5-flash-lite",

    "models/gemini-3.5-flash",

    "models/gemini-3.6-flash",

    "models/gemini-3.7-flash",

    "models/gemini-3.8-flash"
]

response = None

for model_name in models:

    try:

        print(
            f"\nTrying: {model_name}"
        )

        response = (
            client.models.generate_content(
                model=model_name,
                contents=PROMPT
            )
        )

        print(
            f"✅ Success: {model_name}"
        )

        break

    except Exception as e:

        print(
            f"❌ Failed: {model_name}"
        )

        print(e)

# =====================================
# Response Check
# =====================================

if response is None:

    print(
        "\n❌ All Gemini Models Failed."
    )

    exit()

# =====================================
# Extract SQL
# =====================================

sql_query = response.text.strip()

sql_query = (
    sql_query
    .replace("```sql", "")
    .replace("```", "")
    .replace("SQL", "")
    .strip()
)

print(
    "\n✅ GENERATED SQL:\n"
)

print(sql_query)
# =====================================
# Allow User To Modify SQL
# =====================================

print(
    "\n--------------------------------"
)

modify_sql = input(
    "\nDo you want to modify the SQL? (Y/N): "
).strip().upper()

if modify_sql == "Y":

    print(
        "\nEnter your modified SQL."
    )

    print(
        "Type END on a new line when finished.\n"
    )

    lines = []

    while True:

        line = input()

        if line.upper() == "END":

            break

        lines.append(line)

    sql_query = "\n".join(lines)

    print(
        "\n✅ MODIFIED SQL:\n"
    )

    print(sql_query)

# =====================================
# SQL Validation
# =====================================

valid, message = validate_sql(
    sql_query
)

if not valid:

    print(
        "\n❌ SQL Validation Failed"
    )

    print(message)

    exit()

print(
    "\n✅ SQL Validation Passed"
)

# =====================================
# Execute SQL
# =====================================

conn = sqlite3.connect(
    "databases/agent_database.db"
)

try:

    result = pd.read_sql(
        sql_query,
        conn
    )

    print(
        "\n✅ RESULT:\n"
    )

    print(result)

    # =====================================
    # Create Unique Output CSV
    # =====================================

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    safe_filename = re.sub(
        r'[^a-zA-Z0-9 ]',
        '',
        question
    )

    safe_filename = (
        safe_filename
        .replace(" ", "_")
    )

    unique_csv = os.path.join(
        "output",
        f"{timestamp}_{safe_filename}.csv"
    )

    result.to_csv(
        unique_csv,
        index=False
    )

    # =====================================
    # Latest Result File
    # =====================================

    result.to_csv(
        "output/query_result.csv",
        index=False
    )

    print(
        f"\n✅ Saved Query Result: {unique_csv}"
    )

    print(
        "\n✅ query_result.csv updated"
    )

except Exception as e:

    print(
        "\n❌ SQL Execution Error"
    )

    print(e)

conn.close()