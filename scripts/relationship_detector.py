import json
import os

SCHEMA_FOLDER = "schemas"

schemas = {}

# ----------------------------
# Load all schema files
# ----------------------------

for file in os.listdir(SCHEMA_FOLDER):

    if file.endswith(".json"):

        path = os.path.join(
            SCHEMA_FOLDER,
            file
        )

        with open(path, "r") as f:

            schemas[file] = json.load(f)

# ----------------------------
# Find relationships
# ----------------------------

relationships = []

schema_list = list(
    schemas.items()
)

for i in range(len(schema_list)):

    table1_name, table1 = schema_list[i]

    for j in range(i + 1, len(schema_list)):

        table2_name, table2 = schema_list[j]

        cols1 = {
            c["column"]: c
            for c in table1["columns"]
        }

        cols2 = {
            c["column"]: c
            for c in table2["columns"]
        }

        common_columns = set(
            cols1.keys()
        ).intersection(
            cols2.keys()
        )

        for col in common_columns:

            relationships.append({

                "source_table":
                table1["table_name"],

                "target_table":
                table2["table_name"],

                "column":
                col,

                "source_dtype":
                cols1[col]["dtype"],

                "target_dtype":
                cols2[col]["dtype"],

                "confidence":
                1.0
            })

# ----------------------------
# Save Result
# ----------------------------

output = {
    "relationship_count":
    len(relationships),

    "relationships":
    relationships
}

with open(
    "metadata/relationships.json",
    "w"
) as f:

    json.dump(
        output,
        f,
        indent=4
    )

print(
    f"\n✅ {len(relationships)} relationships discovered"
)

print(
    "✅ relationships.json created"
)