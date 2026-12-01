import pandas as pd
import os

for root, dirs, files in os.walk("raw_data"):

    for file in files:

        if file.endswith(".csv"):

            path = os.path.join(root, file)

            try:

                df = pd.read_csv(
                    path,
                    nrows=5
                )

                print("\n" + "=" * 60)
                print(file)
                print("=" * 60)

                print("\nColumns:\n")

                for col in df.columns:
                    print(col)

            except Exception as e:

                print(
                    f"\nERROR: {file}"
                )

                print(e)
