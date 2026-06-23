import pandas as pd
import os

folder = "data/raw"

print("\nLoading datasets...\n")

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        try:
            df = pd.read_csv(path)

            print("=" * 60)
            print(f"FILE : {file}")
            print("=" * 60)

            print(f"\nShape : {df.shape}")

            print("\nColumns:")
            print(df.columns.tolist())

            print("\nData Types:")
            print(df.dtypes)

            print("\nMissing Values:")
            print(df.isnull().sum())

            print("\nDuplicate Rows:")
            print(df.duplicated().sum())

            print("\nFirst 5 Rows:")
            print(df.head())

            print("\n")

        except Exception as e:
            print(f"Error reading {file}: {e}")