import streamlit as st
import pandas as pd
from modules.data_loader import load_data
from modules.data_quality import quality_summary
from modules.data_cleaning import clean_data
from modules.analytics import numeric_summary, make_chart, correlation_matrix, generate_insights
from modules.pivot_analysis import build_pivot
from modules.reports import excel_report, pdf_report
from utils.helpers import apply_theme

st.set_page_config(page_title="DataLens | Smart Analytics", page_icon="📊", layout="wide")
apply_theme()

if "raw_df" not in st.session_state:
    st.session_state.raw_df = None
if "clean_df" not in st.session_state:
    st.session_state.clean_df = None
if "filename" not in st.session_state:
    st.session_state.filename = None

with st.sidebar:
    st.markdown("# ◈ DataLens")
    st.caption("SMART DATA ANALYSIS PLATFORM")
    page = st.radio(
        "WORKSPACE",
        ["Dashboard", "Data Explorer", "Data Quality", "Data Cleaning",
         "Analytics", "Pivot Table", "Reports"],
        label_visibility="visible"
    )
    st.divider()
    uploaded = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
    if uploaded is not None:
        try:
            df_new = load_data(uploaded)
            st.session_state.raw_df = df_new
            st.session_state.clean_df = df_new.copy()
            st.session_state.filename = uploaded.name
            st.success("Dataset loaded")
        except Exception as exc:
            st.error(f"Could not read file: {exc}")
    if st.session_state.raw_df is not None:
        st.caption(f"Current file: {st.session_state.filename}")
        if st.button("Clear current dataset", use_container_width=True):
            st.session_state.raw_df = None
            st.session_state.clean_df = None
            st.session_state.filename = None
            st.rerun()

df = st.session_state.raw_df
clean_df = st.session_state.clean_df

st.markdown('<div class="topline">DAT A LENS <span> / ANALYTICS WORKSPACE</span></div>', unsafe_allow_html=True)
st.title(page)

if df is None:
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">INTELLIGENT DATA WORKSPACE</div>
      <h1>Turn raw data into<br><span>clear decisions.</span></h1>
      <p>Upload a CSV or Excel file to inspect data quality, clean records,
      explore patterns, build pivot tables and export a report.</p>
    </div>
    """, unsafe_allow_html=True)
    st.info("Upload a CSV or XLSX file from the left sidebar to begin. A sample job-market dataset can be used for testing.")
    st.stop()

if page == "Dashboard":
    q = quality_summary(df)
    a, b, c, d = st.columns(4)
    a.metric("Total records", f"{len(df):,}")
    b.metric("Columns", f"{len(df.columns):,}")
    c.metric("Missing cells", f"{q['missing_cells']:,}")
    d.metric("Duplicate rows", f"{q['duplicate_rows']:,}")
    st.markdown("### Dataset snapshot")
    left, right = st.columns([1.35, 1])
    with left:
        st.dataframe(df.head(12), use_container_width=True, height=340)
    with right:
        st.markdown("#### Column types")
        type_df = df.dtypes.astype(str).value_counts().rename_axis("Data type").reset_index(name="Columns")
        st.dataframe(type_df, use_container_width=True, hide_index=True)
        st.markdown("#### Data quality")
        missing_pct = (q["missing_cells"] / max(df.size, 1)) * 100
        st.progress(max(0.0, min(1.0, 1 - missing_pct / 100)))
        st.caption(f"{100-missing_pct:.1f}% of cells are populated.")
    st.markdown("### Quick findings")
    for item in generate_insights(df):
        st.write("• " + item)

elif page == "Data Explorer":
    st.markdown("Explore, search and filter the uploaded dataset.")
    search = st.text_input("Search across all columns", placeholder="Type a keyword...")
    view = df.copy()
    if search:
        mask = view.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        view = view[mask]
    chosen = st.multiselect("Choose columns to display", df.columns.tolist(), default=df.columns.tolist())
    st.caption(f"Showing {len(view):,} of {len(df):,} records")
    st.dataframe(view[chosen], use_container_width=True, height=480)
    st.download_button("Download displayed data (CSV)", view[chosen].to_csv(index=False).encode("utf-8-sig"),
                       "datalens_filtered_data.csv", "text/csv")

elif page == "Data Quality":
    q = quality_summary(df)
    x, y, z = st.columns(3)
    x.metric("Missing cells", q["missing_cells"])
    y.metric("Duplicate rows", q["duplicate_rows"])
    z.metric("Columns with missing data", q["columns_with_missing"])
    st.markdown("### Missing values by column")
    st.dataframe(q["missing_table"], use_container_width=True, hide_index=True)
    if q["missing_cells"]:
        st.bar_chart(q["missing_table"].set_index("Column")["Missing %"])
    st.markdown("### Duplicate records")
    dup = df[df.duplicated(keep=False)]
    st.write(f"{len(dup)} rows belong to duplicate groups.")
    if not dup.empty:
        st.dataframe(dup, use_container_width=True)
    st.markdown("### Column profile")
    profile = pd.DataFrame({
        "Column": df.columns,
        "Data type": df.dtypes.astype(str).values,
        "Non-null": df.notna().sum().values,
        "Unique": df.nunique(dropna=True).values
    })
    st.dataframe(profile, use_container_width=True, hide_index=True)

elif page == "Data Cleaning":
    st.markdown("Cleaning is applied to a working copy. The original upload remains unchanged.")
    with st.form("clean_form"):
        remove_dupes = st.checkbox("Remove duplicate rows", value=True)
        missing_method = st.selectbox("Missing-value treatment", [
            "Keep missing values", "Drop rows with any missing value",
            "Fill numeric with median and text with mode", "Fill missing values with zero"
        ])
        submitted = st.form_submit_button("Apply cleaning", type="primary")
    if submitted:
        st.session_state.clean_df = clean_data(df, remove_dupes, missing_method)
        clean_df = st.session_state.clean_df
        st.success("Cleaning applied to the working copy.")
    if clean_df is not None:
        c1, c2, c3 = st.columns(3)
        c1.metric("Original rows", len(df))
        c2.metric("Cleaned rows", len(clean_df), delta=len(clean_df)-len(df))
        c3.metric("Remaining missing cells", int(clean_df.isna().sum().sum()))
        st.dataframe(clean_df.head(30), use_container_width=True)
        st.download_button("Download cleaned CSV", clean_df.to_csv(index=False).encode("utf-8-sig"),
                           "datalens_cleaned_data.csv", "text/csv")

elif page == "Analytics":
    st.markdown("Explore numeric distributions and relationships.")
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()
    if numeric_cols:
        st.markdown("### Statistical summary")
        st.dataframe(numeric_summary(df), use_container_width=True)
        col = st.selectbox("Select a numeric column", numeric_cols)
        chart_type = st.selectbox("Chart type", ["Histogram", "Box plot"])
        fig = make_chart(df, col, chart_type)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No numeric columns were detected in this dataset.")
    if categorical_cols:
        cat = st.selectbox("Category column", categorical_cols)
        counts = df[cat].fillna("Missing").astype(str).value_counts().head(15).rename_axis(cat).reset_index(name="Count")
        st.plotly_chart(make_chart(counts, cat, "Category counts"), use_container_width=True)
    if len(numeric_cols) >= 2:
        st.markdown("### Correlation matrix")
        st.plotly_chart(correlation_matrix(df, numeric_cols), use_container_width=True)
    st.markdown("### Automated observations")
    for item in generate_insights(df):
        st.write("• " + item)

elif page == "Pivot Table":
    st.markdown("Build a pivot table by selecting grouping and value fields.")
    all_cols = df.columns.tolist()
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    row_field = st.selectbox("Rows / group by", all_cols)
    col_choices = ["(None)"] + [c for c in all_cols if c != row_field]
    col_field = st.selectbox("Columns (optional)", col_choices)
    value_choices = ["(Count records)"] + numeric_cols
    value_field = st.selectbox("Values", value_choices)
    agg = st.selectbox("Aggregation", ["sum", "mean", "count", "min", "max"])
    if st.button("Generate pivot table", type="primary"):
        try:
            pivot = build_pivot(df, row_field, col_field, value_field, agg)
            st.dataframe(pivot, use_container_width=True)
            st.download_button("Download pivot CSV", pivot.to_csv().encode("utf-8-sig"),
                               "datalens_pivot_table.csv", "text/csv")
        except Exception as exc:
            st.error(f"Could not build pivot table: {exc}")

elif page == "Reports":
    st.markdown("Create downloadable summaries of the original and cleaned data.")
    q = quality_summary(df)
    summary = {
        "File": st.session_state.filename or "Uploaded dataset",
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing cells": q["missing_cells"],
        "Duplicate rows": q["duplicate_rows"],
        "Numeric columns": len(df.select_dtypes(include="number").columns),
        "Categorical columns": len(df.select_dtypes(exclude="number").columns),
    }
    st.json(summary)
    for item in generate_insights(df):
        st.write("• " + item)
    st.download_button("Download Excel report", excel_report(df, clean_df), "DataLens_Report.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    try:
        st.download_button("Download PDF summary", pdf_report(df, st.session_state.filename or "Dataset"),
                           "DataLens_Summary.pdf", "application/pdf")
    except Exception as exc:
        st.warning(f"PDF export unavailable: {exc}. Check that reportlab is installed.")
