import json

join_plan = {

    "joins": [

        {
            "parent_table": "match_info",
            "child_table": "ball_by_ball",
            "join_column": "match_id"
        },

        {
            "parent_table": "match_info",
            "child_table": "match_players",
            "join_column": "match_id"
        },

        {
            "parent_table": "people",
            "child_table": "match_players",
            "join_column": "identifier"
        }
    ]
}

with open(
    "metadata/join_plan.json",
    "w"
) as f:

    json.dump(
        join_plan,
        f,
        indent=4
    )

print(
    "✅ join_plan.json generated"
)