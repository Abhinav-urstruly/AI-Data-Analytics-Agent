import pandas as pd
import os
import json

RAW_FOLDER = "raw_data"

null_report = {}
duplicate_report = {}
datatype_report = {}
quality_report = {}

for root, dirs, files in os.walk(RAW_FOLDER):

    for file in files:

        if file.endswith(".csv"):

            path = os.path.join(root, file)

            print(
                f"Checking {file}"
            )

            try:

                df = pd.read_csv(
                    path,
                    low_memory=False
                )

                null_report[file] = (
                    df.isnull()
                    .sum()
                    .to_dict()
                )

                duplicate_report[file] = {
                    "duplicate_rows":
                    int(
                        df.duplicated()
                        .sum()
                    )
                }

                datatype_report[file] = {
                    col: str(df[col].dtype)

                    for col in df.columns
                }

                quality_report[file] = {

                    "rows":
                    len(df),

                    "columns":
                    len(df.columns),

                    "missing_values":
                    int(
                        df.isnull()
                        .sum()
                        .sum()
                    ),

                    "duplicate_rows":
                    int(
                        df.duplicated()
                        .sum()
                    )
                }

            except Exception as e:

                print(e)

os.makedirs(
    "metadata",
    exist_ok=True
)

reports = {

    "null_report.json":
    null_report,

    "duplicate_report.json":
    duplicate_report,

    "datatype_report.json":
    datatype_report,

    "data_quality_report.json":
    quality_report
}

for filename, data in reports.items():

    with open(
        f"metadata/{filename}",
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )

print(
    "\n✅ Data Cleaning Intelligence Complete"
)