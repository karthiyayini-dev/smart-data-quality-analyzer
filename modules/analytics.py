import pandas as pd
import plotly.express as px

def numeric_summary(df):
    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        return pd.DataFrame()
    return numeric.describe().T.reset_index(names="Column").round(3)

def make_chart(df, column, chart_type):
    if chart_type == "Histogram":
        return px.histogram(df, x=column, title=f"Distribution of {column}", template="plotly_dark")
    if chart_type == "Box plot":
        return px.box(df, y=column, title=f"Spread and potential outliers: {column}", template="plotly_dark")
    return px.bar(df, x=column, y="Count", title=f"Records by {column}", template="plotly_dark")

def correlation_matrix(df, numeric_cols):
    corr = df[numeric_cols].corr(numeric_only=True)
    return px.imshow(corr, text_auto=".2f", aspect="auto", title="Numeric correlation",
                     color_continuous_scale="Blues", template="plotly_dark")

def generate_insights(df):
    insights = []
    if df.empty:
        return ["The uploaded dataset has no records."]
    missing = int(df.isna().sum().sum())
    duplicates = int(df.duplicated().sum())
    insights.append(f"Dataset contains {len(df):,} records across {len(df.columns)} columns.")
    insights.append(f"{missing:,} missing cells detected ({missing / max(df.size, 1) * 100:.1f}% of all cells).")
    insights.append(f"{duplicates:,} fully duplicated rows detected.")
    numeric = df.select_dtypes(include="number")
    if not numeric.empty:
        col = numeric.count().idxmax()
        if numeric[col].notna().any():
            insights.append(f"'{col}' has the most available numeric observations; its median is {numeric[col].median():,.2f}.")
    categorical = df.select_dtypes(exclude="number")
    if not categorical.empty:
        col = categorical.nunique().idxmax()
        top = categorical[col].dropna().astype(str).value_counts()
        if not top.empty:
            insights.append(f"Most frequent value in '{col}' is '{top.index[0]}' ({top.iloc[0]} records).")
    return insights
