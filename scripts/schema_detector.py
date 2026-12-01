import pandas as pd
import os
import json

RAW_DATA = "raw_data"
SCHEMA_FOLDER = "schemas"

os.makedirs(
    SCHEMA_FOLDER,
    exist_ok=True
)

summary = {
    "tables_found": 0,
    "tables": []
}

for root, dirs, files in os.walk(RAW_DATA):

    for file in files:

        if file.endswith(".csv"):

            path = os.path.join(root, file)

            print(f"\nProcessing {file}")

            try:

                df = pd.read_csv(
                    path,
                    low_memory=False
                )

                schema = {
                    "table_name":
                    file.replace(".csv", ""),

                    "row_count":
                    len(df),

                    "column_count":
                    len(df.columns),

                    "columns": []
                }

                primary_candidates = []

                for col in df.columns:

                    unique_count = int(
                        df[col].nunique()
                    )

                    if unique_count == len(df):

                        primary_candidates.append(
                            col
                        )

                    schema["columns"].append({

                        "column":
                        col,

                        "dtype":
                        str(df[col].dtype),

                        "null_count":
                        int(
                            df[col]
                            .isnull()
                            .sum()
                        ),

                        "unique_count":
                        unique_count
                    })

                schema[
                    "primary_key_candidates"
                ] = primary_candidates

                output_file = os.path.join(
                    SCHEMA_FOLDER,
                    file.replace(
                        ".csv",
                        "_schema.json"
                    )
                )

                with open(
                    output_file,
                    "w"
                ) as f:

                    json.dump(
                        schema,
                        f,
                        indent=4
                    )

                summary["tables_found"] += 1

                summary["tables"].append(
                    file.replace(".csv", "")
                )

                print(
                    "✅ Schema Generated"
                )

            except Exception as e:

                print(
                    f"❌ Error : {e}"
                )

with open(
    "metadata/schema_summary.json",
    "w"
) as f:

    json.dump(
        summary,
        f,
        indent=4
    )

print(
    "\n🎉 ALL SCHEMAS GENERATED"
)