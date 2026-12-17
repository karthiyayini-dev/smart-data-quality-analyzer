import pandas as pd

def clean_data(df, remove_duplicates=True, missing_method="Keep missing values"):
    result = df.copy()
    if remove_duplicates:
        result = result.drop_duplicates()
    if missing_method == "Drop rows with any missing value":
        result = result.dropna()
    elif missing_method == "Fill numeric with median and text with mode":
        for col in result.columns:
            if pd.api.types.is_numeric_dtype(result[col]):
                median = result[col].median()
                if pd.notna(median):
                    result[col] = result[col].fillna(median)
            else:
                mode = result[col].mode(dropna=True)
                if not mode.empty:
                    result[col] = result[col].fillna(mode.iloc[0])
    elif missing_method == "Fill missing values with zero":
        result = result.fillna(0)
    return result
