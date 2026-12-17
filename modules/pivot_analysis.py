import pandas as pd

def build_pivot(df, row_field, col_field, value_field, aggregation):
    if value_field == "(Count records)":
        if col_field == "(None)":
            return df.groupby(row_field, dropna=False).size().to_frame("Record count").reset_index()
        return pd.crosstab(df[row_field], df[col_field], dropna=False)
    values = value_field
    columns = None if col_field == "(None)" else col_field
    return pd.pivot_table(
        df, index=row_field, columns=columns, values=values,
        aggfunc=aggregation, dropna=False, fill_value=0
    ).reset_index()
