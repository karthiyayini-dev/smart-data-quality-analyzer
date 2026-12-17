from io import BytesIO
import pandas as pd
from modules.data_quality import quality_summary

def excel_report(original, cleaned):
    output = BytesIO()
    q = quality_summary(original)
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        original.to_excel(writer, sheet_name="Original Data", index=False)
        cleaned.to_excel(writer, sheet_name="Cleaned Data", index=False)
        q["missing_table"].to_excel(writer, sheet_name="Data Quality", index=False)
        original.describe(include="all").T.to_excel(writer, sheet_name="Statistics")
    output.seek(0)
    return output.getvalue()

def pdf_report(df, filename):
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet
    output = BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4)
    styles = getSampleStyleSheet()
    q = quality_summary(df)
    story = [
        Paragraph("DataLens - Dataset Analysis Summary", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Source file: {filename}", styles["Normal"]),
        Paragraph(f"Rows: {len(df):,} | Columns: {len(df.columns):,}", styles["Normal"]),
        Paragraph(f"Missing cells: {q['missing_cells']:,}", styles["Normal"]),
        Paragraph(f"Duplicate rows: {q['duplicate_rows']:,}", styles["Normal"]),
        Spacer(1, 14),
        Paragraph("Missing values by column", styles["Heading2"]),
    ]
    table_data = [["Column", "Missing", "Missing %"]]
    for _, row in q["missing_table"].iterrows():
        table_data.append([str(row["Column"]), str(row["Missing values"]), f"{row['Missing %']}%"])
    table = Table(table_data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#172B46")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.4, colors.lightgrey),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.whitesmoke, colors.white]),
        ("PADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(table)
    doc.build(story)
    output.seek(0)
    return output.getvalue()
