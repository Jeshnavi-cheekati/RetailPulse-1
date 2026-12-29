
import streamlit as st
import pandas as pd

from pathlib import Path
from modules.theme import (
    apply_dark_theme,
    render_brand,
    render_page_header,
    render_footer
)

st.set_page_config(
    page_title="RetailPulse | Business Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_dark_theme()

from modules.data_cleaning import clean_retail_data

from modules.analytics import (
    calculate_kpis,
    monthly_sales_analysis,
    monthly_growth_analysis,
    top_products_analysis,
    country_sales_analysis,
    customer_analysis,
    return_analysis,
    generate_business_insights,
    revenue_forecast,
    rfm_customer_analysis,
    rfm_segment_summary,
    product_performance_analysis,
    seasonality_analysis
)

from modules.visualizations import (
    monthly_sales_chart,
    monthly_growth_chart,
    top_products_chart,
    country_sales_chart,
    country_pie_chart,
    revenue_forecast_chart,
    rfm_segment_chart,
    product_performance_chart,
    seasonality_chart
)

from modules.reporting import (
    create_excel_report,
    create_pdf_report
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================




# ==================================================
# DATA LOADING
# ==================================================

@st.cache_data
def load_data(file, file_type):

    if file_type == "excel":
        return pd.read_excel(file)

    if file_type == "csv":
        return pd.read_csv(file)

    raise ValueError("Unsupported file format")


with st.sidebar:

    render_brand()

    st.markdown("### Dashboard Controls")

    st.caption("Upload your retail dataset")

    uploaded_file = st.file_uploader(
        "Choose Excel or CSV",
        type=["xlsx", "csv"],
        label_visibility="collapsed"
    )

    # Your existing filters and navigation

st.sidebar.caption("Retail Business Intelligence Platform")
st.sidebar.divider()

default_file = (
    Path(__file__).parent / "data" / "Online Retail.xlsx"
)

try:

    if uploaded_file is not None:

        file_type = (
            "excel"
            if uploaded_file.name.lower().endswith(".xlsx")
            else "csv"
        )

        df = load_data(uploaded_file, file_type)

    elif default_file.exists():

        df = load_data(str(default_file), "excel")

    else:

        st.error("Dataset not found. Please upload your dataset.")
        st.stop()

except Exception as error:

    st.error(f"Unable to load dataset: {error}")
    st.stop()


# ==================================================
# DATA VALIDATION
# ==================================================

required_columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:

    st.error(f"Missing dataset columns: {missing_columns}")
    st.stop()


df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df = df.dropna(subset=["InvoiceDate"])


# ==================================================
# DATA CLEANING
# ==================================================

sales, returns = clean_retail_data(df)

if sales.empty:

    st.warning("No valid sales records found.")
    st.stop()


# ==================================================
# GLOBAL FILTERS
# ==================================================

st.sidebar.header("🔎 Dashboard Filters")

min_date = sales["InvoiceDate"].min().date()
max_date = sales["InvoiceDate"].max().date()

date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if not isinstance(date_range, (tuple, list)) or len(date_range) != 2:

    st.warning("Please select a start date and end date.")
    st.stop()

start_date, end_date = date_range

if start_date > end_date:

    st.error("Start date cannot be after end date.")
    st.stop()


# Country filter

country_options = sorted(
    sales["Country"].dropna().unique().tolist()
)

selected_countries = st.sidebar.multiselect(
    "Countries",
    options=country_options,
    default=country_options
)


if not selected_countries:

    st.warning("Select at least one country.")
    st.stop()


# Product filter

product_options = sorted(
    sales["Description"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)

selected_products = st.sidebar.multiselect(
    "Products (leave empty for all products)",
    options=product_options,
    default=[]
)


# ==================================================
# APPLY FILTERS
# ==================================================

filtered_sales = sales[
    (sales["InvoiceDate"].dt.date >= start_date) &
    (sales["InvoiceDate"].dt.date <= end_date) &
    (sales["Country"].isin(selected_countries))
].copy()


if selected_products:

    filtered_sales = filtered_sales[
        filtered_sales["Description"].isin(selected_products)
    ].copy()


if filtered_sales.empty:

    st.warning("No sales data available for the selected filters.")
    st.stop()


filtered_returns = returns[
    (returns["InvoiceDate"].dt.date >= start_date) &
    (returns["InvoiceDate"].dt.date <= end_date) &
    (returns["Country"].isin(selected_countries))
].copy()


if selected_products:

    filtered_returns = filtered_returns[
        filtered_returns["Description"].isin(selected_products)
    ].copy()


# ==================================================
# CALCULATE ANALYTICS
# ==================================================

kpis = calculate_kpis(filtered_sales)

monthly_data = monthly_sales_analysis(filtered_sales)

growth_data = monthly_growth_analysis(filtered_sales)

products_data = top_products_analysis(filtered_sales)

countries_data = country_sales_analysis(filtered_sales)

customers_data = customer_analysis(filtered_sales)

returns_data = return_analysis(filtered_returns)

business_insights = generate_business_insights(filtered_sales)

forecast_data = revenue_forecast(
    filtered_sales,
    forecast_months=3
)

rfm_data = rfm_customer_analysis(filtered_sales)

rfm_summary = rfm_segment_summary(rfm_data)

product_data = product_performance_analysis(filtered_sales)

seasonal_data = seasonality_analysis(filtered_sales)


# ==================================================
# DASHBOARD NAVIGATION
# ==================================================

st.sidebar.divider()

st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Revenue Analytics",
        "Customer Analytics",
        "Product Analytics",
        "Forecasting",
        "Seasonality",
        "Reports"
    ],
    label_visibility="collapsed"
)


# ==================================================
# HEADER
# ==================================================


# ==================================================
# PAGE 1: OVERVIEW
# ==================================================

if page == "Overview":

    render_page_header("Business Overview", "Monitor retail performance, revenue trends and operational signals at a glance.", "EXECUTIVE OVERVIEW")

    st.write(
        "Monitor overall retail performance through "
        "key business metrics and automated insights."
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Revenue",
        f"£{kpis['Total Revenue']:,.2f}"
    )

    col2.metric(
        "Orders",
        f"{kpis['Total Orders']:,}"
    )

    col3.metric(
        "Customers",
        f"{kpis['Total Customers']:,}"
    )

    col4.metric(
        "Products",
        f"{kpis['Total Products']:,}"
    )

    col5.metric(
        "Average Order Value",
        f"£{kpis['Average Order Value']:,.2f}"
    )

    st.divider()

    st.subheader("Monthly Revenue Trend")

    st.plotly_chart(
        monthly_sales_chart(monthly_data),
        use_container_width=True
    )

    st.divider()

    st.subheader("Top Products")

    st.plotly_chart(
        top_products_chart(products_data),
        use_container_width=True
    )

    st.divider()

    st.subheader("Automated Business Insights")

    for title, description in business_insights.items():

        st.markdown(f"**{title}**")
        st.info(description)

    st.divider()

    st.subheader("Returns and Cancellations")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Return/Cancellation Records",
        returns_data["Return/Cancellation Records"]
    )

    col2.metric(
        "Negative Quantity Records",
        returns_data["Negative Quantity Records"]
    )

    col3.metric(
        "Cancelled Invoice Records",
        returns_data["Cancelled Invoice Records"]
    )


# ==================================================
# PAGE 2: REVENUE ANALYTICS
# ==================================================

elif page == "Revenue Analytics":

    render_page_header("Revenue Analytics", "Track revenue movement, month-over-month growth and geographic contribution.", "PERFORMANCE ANALYTICS")

    st.subheader("Monthly Revenue")

    st.plotly_chart(
        monthly_sales_chart(monthly_data),
        use_container_width=True
    )

    st.subheader("Month-over-Month Growth")

    valid_growth = growth_data.dropna(
        subset=["MoM Growth (%)"]
    )

    if not valid_growth.empty:

        latest = valid_growth.iloc[-1]

        best = valid_growth.loc[
            valid_growth["MoM Growth (%)"].idxmax()
        ]

        worst = valid_growth.loc[
            valid_growth["MoM Growth (%)"].idxmin()
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Latest Growth",
            f"{latest['MoM Growth (%)']:+.2f}%",
            latest["Month"]
        )

        col2.metric(
            "Best Growth",
            f"{best['MoM Growth (%)']:+.2f}%",
            best["Month"]
        )

        col3.metric(
            "Worst Growth",
            f"{worst['MoM Growth (%)']:+.2f}%",
            worst["Month"]
        )

        st.plotly_chart(
            monthly_growth_chart(growth_data),
            use_container_width=True
        )

    else:

        st.info("At least two months are required for MoM analysis.")

    st.subheader("Monthly Revenue Details")

    st.dataframe(
        monthly_data,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Country Revenue")

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            country_sales_chart(countries_data),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            country_pie_chart(countries_data),
            use_container_width=True
        )


# ==================================================
# PAGE 3: CUSTOMER ANALYTICS
# ==================================================

elif page == "Customer Analytics":

    render_page_header("Customer Analytics", "Explore customer activity, repeat purchasing and RFM segments.", "CUSTOMER INTELLIGENCE")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Identified Customers",
        customers_data["Identified Customers"]
    )

    col2.metric(
        "Repeat Customers",
        customers_data["Repeat Customers"]
    )

    col3.metric(
        "One-Time Customers",
        customers_data["One-Time Customers"]
    )

    st.divider()

    st.subheader("RFM Customer Segmentation")

    if not rfm_summary.empty:

        st.plotly_chart(
            rfm_segment_chart(rfm_summary),
            use_container_width=True
        )

        st.subheader("Customer Segment Summary")

        st.dataframe(
            rfm_summary,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Customer RFM Details")

        st.dataframe(
            rfm_data,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No identified customers available for RFM analysis.")

    st.caption(
        "RFM segments are heuristic classifications. "
        "Customers without CustomerID are excluded."
    )


# ==================================================
# PAGE 4: PRODUCT ANALYTICS
# ==================================================

elif page == "Product Analytics":

    render_page_header("Product Analytics", "Understand product contribution and revenue-based performance groups.", "PRODUCT INTELLIGENCE")

    st.subheader("Top 10 Products by Revenue")

    st.plotly_chart(
        top_products_chart(products_data),
        use_container_width=True
    )

    st.divider()

    st.subheader("Product Performance Classification")

    if not product_data.empty:

        st.plotly_chart(
            product_performance_chart(product_data),
            use_container_width=True
        )

        st.subheader("Product Performance Details")

        st.dataframe(
            product_data,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Product Performance Summary")

        performance_summary = (
            product_data.groupby("Performance", as_index=False)
            .agg(
                Products=("StockCode", "count"),
                Revenue=("Revenue", "sum")
            )
        )

        st.dataframe(
            performance_summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No product data available.")


# ==================================================
# PAGE 5: FORECASTING
# ==================================================

elif page == "Forecasting":

    render_page_header("Revenue Forecasting", "Review an exploratory trend-based projection from the selected sales data.", "FORWARD VIEW")

    forecast_months = st.slider(
        "Forecast period (months)",
        min_value=1,
        max_value=12,
        value=3
    )

    forecast_data = revenue_forecast(
        filtered_sales,
        forecast_months
    )

    if forecast_data.empty:

        st.warning(
            "At least four months of historical data "
            "are required for forecasting."
        )

    else:

        st.plotly_chart(
            revenue_forecast_chart(forecast_data),
            use_container_width=True
        )

        future_data = forecast_data.dropna(
            subset=["Forecast Revenue"]
        )

        if not future_data.empty:

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Forecast Revenue",
                f"£{future_data['Forecast Revenue'].sum():,.2f}"
            )

            col2.metric(
                "Average Monthly Forecast",
                f"£{future_data['Forecast Revenue'].mean():,.2f}"
            )

        st.subheader("Forecast Details")

        st.dataframe(
            forecast_data,
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "This is an exploratory linear-trend forecast, "
            "not a guaranteed revenue prediction."
        )


# ==================================================
# PAGE 6: SEASONALITY
# ==================================================

elif page == "Seasonality":

    render_page_header("Sales Seasonality", "Compare average revenue patterns across calendar months.", "TEMPORAL ANALYTICS")

    if not seasonal_data.empty:

        st.plotly_chart(
            seasonality_chart(seasonal_data),
            use_container_width=True
        )

        best_month = seasonal_data.loc[
            seasonal_data["Average_Revenue"].idxmax()
        ]

        col1, col2 = st.columns(2)

        col1.metric(
            "Highest Average Revenue Month",
            best_month["Month"]
        )

        col2.metric(
            "Average Revenue",
            f"£{best_month['Average_Revenue']:,.2f}"
        )

        st.subheader("Seasonality Details")

        st.dataframe(
            seasonal_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Monthly averages are calculated across the available "
            "years within the selected data."
        )

    else:

        st.info("No seasonality data available.")


# ==================================================
# PAGE 7: REPORTS
# ==================================================

elif page == "Reports":

    render_page_header("Business Reports", "Export business reporting based on the active date, country and product filters.", "REPORTING CENTRE")

    st.write(
        "Generate downloadable reports using the currently "
        "selected date, country and product filters."
    )

    report_data = {

        "KPI Summary": pd.DataFrame(
            [{"Metric": key, "Value": value} for key, value in kpis.items()]
        ),

        "Filtered Sales": filtered_sales,

        "Monthly Sales": monthly_data,

        "Monthly Growth": growth_data,

        "Top Products": products_data,

        "Country Sales": countries_data,

        "Customer Segments": rfm_summary,

        "Customer RFM": rfm_data,

        "Product Performance": product_data,

        "Seasonality": seasonal_data,

        "Forecast": forecast_data,

        "Return Analysis": pd.DataFrame(
            [{"Metric": key, "Value": value}
             for key, value in returns_data.items()]
        ),

        "Business Insights": pd.DataFrame(
            [{"Insight": key, "Details": value}
             for key, value in business_insights.items()]
        )
    }

    st.subheader("Excel Business Report")

    excel_file = create_excel_report(report_data)

    st.download_button(
        label="📊 Download Excel Report",
        data=excel_file,
        file_name="RetailPulse_Business_Report.xlsx",
        mime=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    st.divider()

    st.subheader("PDF Business Report")

    pdf_file = create_pdf_report(
        kpis,
        report_data
    )

    st.download_button(
        label="📄 Download PDF Report",
        data=pdf_file,
        file_name="RetailPulse_Business_Report.pdf",
        mime="application/pdf"
    )


# ==================================================
# FOOTER
# ==================================================

render_footer()
