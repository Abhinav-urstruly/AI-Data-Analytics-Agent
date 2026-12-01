import pandas as pd
import json
import os

# locate file
csv_path = "raw_data/IPL/cricket_columns.csv"

df = pd.read_csv(csv_path)

business_dictionary = {}

for _, row in df.iterrows():

    column_name = str(row["column"])

    description = str(row["description"])

    business_dictionary[column_name] = description

os.makedirs(
    "metadata",
    exist_ok=True
)

with open(
    "metadata/business_dictionary.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        business_dictionary,
        f,
        indent=4
    )

print(
    "✅ business_dictionary.json generated"
)