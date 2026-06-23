import pandas as pd
import os

folder = "data/raw"

report = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        try:

            df = pd.read_csv(path)

            report.append({
                "file": file,
                "rows": df.shape[0],
                "columns": df.shape[1],
                "missing_values": int(df.isnull().sum().sum()),
                "duplicates": int(df.duplicated().sum())
            })

        except Exception as e:

            report.append({
                "file": file,
                "error": str(e)
            })

report_df = pd.DataFrame(report)

report_df.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

print("Report Generated")