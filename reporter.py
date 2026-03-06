import pandas as pd
import os

def export_report(df, analyzer, path="data/reports/sales_report.xlsx"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with pd.ExcelWriter(path) as writer:
        pd.DataFrame([analyzer.basic_stats()]).to_excel(writer, sheet_name="Summary", index=False)
        analyzer.sales_by_category().to_excel(writer, sheet_name="Category Sales")
        analyzer.monthly_trend().to_excel(writer, sheet_name="Monthly Trend")
        df.head(500).to_excel(writer, sheet_name="Sample Data", index=False)

    print("📄 Report exported to", path)
    