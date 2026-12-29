
import numpy as np
import pandas as pd


# --------------------------------------------------
# PHASE 1: CORE SALES ANALYTICS
# --------------------------------------------------

def calculate_kpis(sales):

    total_revenue = sales["Revenue"].sum()
    total_orders = sales["InvoiceNo"].nunique()
    total_customers = sales["CustomerID"].nunique()
    total_products = sales["StockCode"].nunique()

    average_order_value = (
        total_revenue / total_orders if total_orders > 0 else 0
    )

    return {
        "Total Revenue": round(total_revenue, 2),
        "Total Orders": int(total_orders),
        "Total Customers": int(total_customers),
        "Total Products": int(total_products),
        "Average Order Value": round(average_order_value, 2)
    }


def monthly_sales_analysis(sales):

    data = sales.copy()

    data["Month"] = (
        data["InvoiceDate"].dt.to_period("M").astype(str)
    )

    return (
        data.groupby("Month", as_index=False)["Revenue"]
        .sum()
        .sort_values("Month")
    )


def monthly_growth_analysis(sales):

    if sales.empty:
        return pd.DataFrame(
            columns=[
                "Month",
                "Revenue",
                "Previous Month Revenue",
                "MoM Growth (%)"
            ]
        )

    monthly = (
        sales.set_index("InvoiceDate")
        .resample("MS")["Revenue"]
        .sum()
        .reset_index()
    )

    monthly.rename(
        columns={"InvoiceDate": "Month"},
        inplace=True
    )

    monthly["Month"] = monthly["Month"].dt.strftime("%Y-%m")

    monthly["Previous Month Revenue"] = (
        monthly["Revenue"].shift(1)
    )

    previous = monthly["Previous Month Revenue"]
    monthly["MoM Growth (%)"] = np.where(
        previous > 0,
        (monthly["Revenue"] - previous) / previous * 100,
        np.nan
    )

    monthly["MoM Growth (%)"] = (
        monthly["MoM Growth (%)"].round(2)
    )

    return monthly


def top_products_analysis(sales):

    return (
        sales.groupby("Description", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )


def country_sales_analysis(sales):

    return (
        sales.groupby("Country", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )


def customer_analysis(sales):

    customer_orders = (
        sales.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )

    return {
        "Identified Customers": int(len(customer_orders)),
        "Repeat Customers": int((customer_orders > 1).sum()),
        "One-Time Customers": int((customer_orders == 1).sum())
    }


def return_analysis(returns):

    return {
        "Return/Cancellation Records": int(len(returns)),
        "Negative Quantity Records": int(
            (returns["Quantity"] < 0).sum()
        ),
        "Cancelled Invoice Records": int(
            returns["IsCancelled"].sum()
        )
    }


def generate_business_insights(sales):

    insights = {}

    if sales.empty:
        return {"Status": "No sales data available."}

    monthly = monthly_sales_analysis(sales)

    if not monthly.empty:
        best_month = monthly.loc[monthly["Revenue"].idxmax()]

        insights["Best Revenue Month"] = (
            f"{best_month['Month']} generated "
            f"£{best_month['Revenue']:,.2f}"
        )

    products = top_products_analysis(sales)

    if not products.empty:
        best_product = products.iloc[0]

        insights["Top Product"] = (
            f"{best_product['Description']} generated "
            f"£{best_product['Revenue']:,.2f}"
        )

    countries = country_sales_analysis(sales)

    if not countries.empty:
        best_country = countries.iloc[0]

        insights["Top Market"] = (
            f"{best_country['Country']} contributed "
            f"£{best_country['Revenue']:,.2f}"
        )

    customers = customer_analysis(sales)

    identified = customers["Identified Customers"]
    repeat = customers["Repeat Customers"]

    percentage = (
        repeat / identified * 100 if identified > 0 else 0
    )

    insights["Customer Retention"] = (
        f"{repeat} out of {identified} identified customers "
        f"made repeat purchases ({percentage:.1f}%)."
    )

    return insights


# --------------------------------------------------
# PHASE 2.1: REVENUE FORECASTING
# --------------------------------------------------

def revenue_forecast(sales, forecast_months=3):

    if forecast_months < 1:
        raise ValueError("Forecast months must be at least 1.")

    if sales.empty:
        return pd.DataFrame(
            columns=["Month", "Actual Revenue", "Forecast Revenue"]
        )

    monthly = (
        sales.set_index("InvoiceDate")
        .resample("MS")["Revenue"]
        .sum()
    )

    if len(monthly) < 4:
        return pd.DataFrame(
            columns=["Month", "Actual Revenue", "Forecast Revenue"]
        )

    # Convert dates into sequential numeric values
    x = np.arange(len(monthly))
    y = monthly.values.astype(float)

    # Fit a simple linear trend
    slope, intercept = np.polyfit(x, y, 1)

    # Predict future months
    future_x = np.arange(
        len(monthly),
        len(monthly) + forecast_months
    )

    predictions = slope * future_x + intercept

    # Revenue cannot be negative
    predictions = np.maximum(predictions, 0)

    historical = pd.DataFrame({
        "Month": monthly.index,
        "Actual Revenue": y,
        "Forecast Revenue": np.nan
    })

    future_dates = pd.date_range(
        start=monthly.index[-1] + pd.offsets.MonthBegin(1),
        periods=forecast_months,
        freq="MS"
    )

    future = pd.DataFrame({
        "Month": future_dates,
        "Actual Revenue": np.nan,
        "Forecast Revenue": predictions
    })

    result = pd.concat(
        [historical, future],
        ignore_index=True
    )

    result["Month"] = result["Month"].dt.strftime("%Y-%m")

    result["Actual Revenue"] = result["Actual Revenue"].round(2)
    result["Forecast Revenue"] = result["Forecast Revenue"].round(2)

    return result


# --------------------------------------------------
# PHASE 2.2: RFM CUSTOMER SEGMENTATION
# --------------------------------------------------

def rfm_customer_analysis(sales):

    data = sales.dropna(subset=["CustomerID"]).copy()

    if data.empty:
        return pd.DataFrame()

    reference_date = (
        data["InvoiceDate"].max() + pd.Timedelta(days=1)
    )

    rfm = (
        data.groupby("CustomerID")
        .agg(
            Recency=("InvoiceDate", lambda x: (
                reference_date - x.max()
            ).days),
            Frequency=("InvoiceNo", "nunique"),
            Monetary=("Revenue", "sum")
        )
        .reset_index()
    )

    # Higher recency score means more recent activity.
    # Higher frequency and monetary scores mean greater value.
    rfm["R_Score"] = (
        6 - rfm["Recency"].rank(method="first", pct=True)
        .mul(5).apply(np.ceil).astype(int)
    )

    rfm["F_Score"] = (
        rfm["Frequency"].rank(method="first", pct=True)
        .mul(5).apply(np.ceil).astype(int)
    )

    rfm["M_Score"] = (
        rfm["Monetary"].rank(method="first", pct=True)
        .mul(5).apply(np.ceil).astype(int)
    )

    rfm["RFM_Score"] = (
        rfm["R_Score"] +
        rfm["F_Score"] +
        rfm["M_Score"]
    )

    def assign_segment(row):

        r = row["R_Score"]
        f = row["F_Score"]
        m = row["M_Score"]

        if r >= 4 and f >= 4 and m >= 4:
            return "Champions"

        elif f >= 4 and r >= 3:
            return "Loyal Customers"

        elif r >= 4 and f <= 2:
            return "New Customers"

        elif r <= 2 and f >= 3:
            return "At Risk"

        elif r >= 3 and f >= 3:
            return "Potential Loyal"

        else:
            return "Others"

    rfm["Segment"] = rfm.apply(assign_segment, axis=1)

    return rfm.sort_values(
        "Monetary",
        ascending=False
    )


def rfm_segment_summary(rfm):

    if rfm.empty:
        return pd.DataFrame(
            columns=["Segment", "Customers", "Revenue"]
        )

    return (
        rfm.groupby("Segment", as_index=False)
        .agg(
            Customers=("CustomerID", "count"),
            Revenue=("Monetary", "sum")
        )
        .sort_values("Customers", ascending=False)
    )


# --------------------------------------------------
# PHASE 2.3: PRODUCT PERFORMANCE ANALYSIS
# --------------------------------------------------

def product_performance_analysis(sales):

    if sales.empty:
        return pd.DataFrame()

    products = (
        sales.groupby("StockCode", as_index=False)
        .agg(
            Product=("Description", "first"),
            Revenue=("Revenue", "sum"),
            Quantity_Sold=("Quantity", "sum"),
            Orders=("InvoiceNo", "nunique")
        )
    )

    total_revenue = products["Revenue"].sum()

    products["Revenue Share (%)"] = (
        products["Revenue"] / total_revenue * 100
        if total_revenue > 0 else 0
    )

    products = products.sort_values(
        "Revenue",
        ascending=False
    ).reset_index(drop=True)

    products["Cumulative Revenue Share (%)"] = (
        products["Revenue Share (%)"].cumsum()
    )

    products["Performance"] = np.select(
        [
            products["Cumulative Revenue Share (%)"] <= 80,
            products["Cumulative Revenue Share (%)"] <= 95
        ],
        [
            "High Performer",
            "Medium Performer"
        ],
        default="Low Performer"
    )

    return products


# --------------------------------------------------
# PHASE 2.4: SEASONALITY ANALYSIS
# --------------------------------------------------

def seasonality_analysis(sales):

    if sales.empty:
        return pd.DataFrame(
            columns=["Month Number", "Month", "Average Revenue"]
        )

    data = sales.copy()

    data["Year"] = data["InvoiceDate"].dt.year
    data["Month Number"] = data["InvoiceDate"].dt.month

    monthly = (
        data.groupby(
            ["Year", "Month Number"],
            as_index=False
        )["Revenue"]
        .sum()
    )

    seasonal = (
        monthly.groupby("Month Number", as_index=False)
        .agg(
            Average_Revenue=("Revenue", "mean"),
            Total_Revenue=("Revenue", "sum"),
            Years_Observed=("Year", "nunique")
        )
    )

    month_names = {
        1: "January", 2: "February", 3: "March",
        4: "April", 5: "May", 6: "June",
        7: "July", 8: "August", 9: "September",
        10: "October", 11: "November", 12: "December"
    }

    seasonal["Month"] = (
        seasonal["Month Number"].map(month_names)
    )

    seasonal["Average_Revenue"] = (
        seasonal["Average_Revenue"].round(2)
    )

    seasonal["Total_Revenue"] = (
        seasonal["Total_Revenue"].round(2)
    )

    return seasonal.sort_values("Month Number")
