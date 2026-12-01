import pandas as pd
import os

RAW_FOLDER = "raw_data"
CLEAN_FOLDER = "cleaned_data"

os.makedirs(
    CLEAN_FOLDER,
    exist_ok=True
)

for root, dirs, files in os.walk(RAW_FOLDER):

    for file in files:

        if not file.endswith(".csv"):
            continue

        path = os.path.join(
            root,
            file
        )

        print(
            f"\nCleaning: {file}"
        )

        try:

            df = pd.read_csv(
                path,
                low_memory=False
            )

            # ==========================
            # Remove Duplicates
            # ==========================

            rows_before = len(df)

            df = df.drop_duplicates()

            duplicates_removed = (
                rows_before - len(df)
            )

            # ==========================
            # Clean Columns
            # ==========================

            for col in df.columns:

                # NUMERIC COLUMNS
                if pd.api.types.is_numeric_dtype(
                    df[col]
                ):

                    median_value = (
                        df[col]
                        .median()
                    )

                    df[col] = (
                        df[col]
                        .fillna(
                            median_value
                        )
                    )

                # TEXT COLUMNS
                else:

                    df[col] = (
                        df[col]
                        .fillna("Unknown")
                        .astype(str)
                        .str.strip()
                    )

            # ==========================
            # Save Cleaned File
            # ==========================

            output_file = os.path.join(
                CLEAN_FOLDER,
                file.replace(
                    ".csv",
                    "_cleaned.csv"
                )
            )

            df.to_csv(
                output_file,
                index=False
            )

            print(
                f"✅ Saved: {output_file}"
            )

            print(
                f"✅ Duplicates Removed: {duplicates_removed}"
            )

        except Exception as e:

            print(
                f"❌ Error cleaning {file}"
            )

            print(e)

print(
    "\n🎉 Data Cleaning Complete!"
)