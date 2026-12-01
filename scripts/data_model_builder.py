import json
import os

data_model = {

    "fact_tables": [
        "ball_by_ball"
    ],

    "dimension_tables": [
        "match_info",
        "people"
    ],

    "bridge_tables": [
        "match_players"
    ],

    "metadata_tables": [
        "cricket_columns"
    ]
}

relationship_file = (
    "metadata/strong_relationships.json"
)

try:

    with open(
        relationship_file,
        "r"
    ) as f:

        relationships = json.load(f)

except:

    relationships = {
        "strong_relationships": []
    }

data_model["relationships"] = relationships

with open(
    "metadata/data_model.json",
    "w"
) as f:

    json.dump(
        data_model,
        f,
        indent=4
    )

print(
    "✅ data_model.json generated"
)