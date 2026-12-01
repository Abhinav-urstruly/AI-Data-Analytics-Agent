import sqlite3

DB_PATH = "databases/agent_database.db"


# ==========================================
# Load Database Metadata
# ==========================================

def get_database_metadata():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = [row[0] for row in cursor.fetchall()]

    metadata = {}

    for table in tables:

        cursor.execute(
            f"PRAGMA table_info({table})"
        )

        columns = [
            row[1]
            for row in cursor.fetchall()
        ]

        metadata[table] = columns

    conn.close()

    return metadata


# ==========================================
# Validate SQL
# ==========================================

def validate_sql(sql_query):

    sql_lower = sql_query.lower()

    # --------------------------------------
    # Dangerous SQL Check
    # --------------------------------------

    dangerous_keywords = [

        "drop",

        "delete",

        "update",

        "alter",

        "truncate",

        "insert"
    ]

    for keyword in dangerous_keywords:

        if keyword in sql_lower:

            return (

                False,

                f"❌ Dangerous SQL Detected: {keyword.upper()}"
            )

    # --------------------------------------
    # Load Metadata
    # --------------------------------------

    metadata = get_database_metadata()

    # --------------------------------------
    # Table Validation
    # --------------------------------------

    found_tables = []

    for table in metadata.keys():

        if table.lower() in sql_lower:

            found_tables.append(table)

    if len(found_tables) == 0:

        return (

            False,

            "❌ No Valid Table Found"
        )

    return (

        True,

        "✅ SQL Validation Passed"
    )


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    test_sql = """
    SELECT striker,
           SUM(runs_off_bat)
    FROM ball_by_ball
    GROUP BY striker
    """

    status, message = validate_sql(
        test_sql
    )

    print()

    print("Validation Status:")

    print(status)

    print()

    print("Message:")

    print(message)