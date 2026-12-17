import pandas as pd

def quality_summary(df):
    missing_count = df.isna().sum()
    missing_table = pd.DataFrame({
        "Column": df.columns,
        "Missing values": missing_count.values,
        "Missing %": (missing_count.values / max(len(df), 1) * 100).round(2),
        "Data type": df.dtypes.astype(str).values,
        "Unique values": df.nunique(dropna=True).values,
    }).sort_values("Missing %", ascending=False)
    return {
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "columns_with_missing": int((missing_count > 0).sum()),
        "missing_table": missing_table,
    }
