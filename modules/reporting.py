
import pandas as pd
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# --------------------------------------------------
# EXCEL REPORT GENERATOR
# --------------------------------------------------

def create_excel_report(report_data):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        used_sheet_names = set()

        for sheet_name, dataframe in report_data.items():

            if not isinstance(dataframe, pd.DataFrame):
                continue

            base_name = str(sheet_name)
            for character in ["\\", "/", "*", "?", ":", "[", "]"]:
                base_name = base_name.replace(character, "_")
            base_name = base_name.strip("'")[:31] or "Report"

            safe_name = base_name
            suffix = 1
            while safe_name.casefold() in used_sheet_names:
                ending = f"_{suffix}"
                safe_name = f"{base_name[:31-len(ending)]}{ending}"
                suffix += 1

            used_sheet_names.add(safe_name.casefold())
            dataframe.to_excel(
                writer,
                sheet_name=safe_name,
                index=False
            )

    output.seek(0)

    return output.getvalue()


# --------------------------------------------------
# PDF REPORT GENERATOR
# --------------------------------------------------

def create_pdf_report(kpis, report_data):

    output = BytesIO()

    document = SimpleDocTemplate(
        output,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=35,
        bottomMargin=35
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "RetailPulse - Business Intelligence Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 12))

    elements.append(
        Paragraph(
            "Retail Sales Performance Summary",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 10))

    # KPI table
    kpi_table_data = [
        ["KPI", "Value"]
    ]

    for key, value in kpis.items():

        if isinstance(value, (int, float)):
            formatted_value = f"{value:,.2f}"
        else:
            formatted_value = str(value)

        kpi_table_data.append(
            [key, formatted_value]
        )

    kpi_table = Table(
        kpi_table_data,
        colWidths=[3 * inch, 2 * inch]
    )

    kpi_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B53")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ])
    )

    elements.append(kpi_table)
    elements.append(Spacer(1, 20))

    # Add selected analysis tables to PDF
    selected_sheets = [
        "Monthly Sales",
        "Top Products",
        "Country Sales",
        "Customer Segments",
        "Seasonality",
        "Return Analysis",
        "Business Insights"
    ]

    for sheet_name in selected_sheets:

        dataframe = report_data.get(sheet_name)

        if not isinstance(dataframe, pd.DataFrame):
            continue

        if dataframe.empty:
            continue

        elements.append(
            Paragraph(sheet_name, styles["Heading2"])
        )

        elements.append(Spacer(1, 8))

        display_data = dataframe.head(10).copy()

        display_data = display_data.fillna("")

        table_data = [
            [str(column) for column in display_data.columns]
        ]

        for row in display_data.itertuples(index=False, name=None):

            formatted_row = []

            for value in row:

                if isinstance(value, float):
                    formatted_row.append(f"{value:,.2f}")
                else:
                    formatted_row.append(str(value))

            table_data.append(formatted_row)

        pdf_table = Table(
            table_data,
            repeatRows=1
        )

        pdf_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B53")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 7),
                ("PADDING", (0, 0), (-1, -1), 5),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
            ])
        )

        elements.append(pdf_table)
        elements.append(Spacer(1, 15))

    document.build(elements)

    output.seek(0)

    return output.getvalue()
