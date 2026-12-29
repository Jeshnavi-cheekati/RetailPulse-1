"""Data cleaning utilities for RetailPulse."""

import pandas as pd


def clean_retail_data(df):
    """Return valid sales and return/cancellation records.

    Numeric fields are coerced safely so malformed CSV values do not crash
    the dashboard. Rows without a usable invoice date are removed upstream.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    required = [
        "InvoiceNo", "StockCode", "Description", "Quantity",
        "InvoiceDate", "UnitPrice", "CustomerID", "Country"
    ]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    data = df.copy()
    data = data.drop_duplicates()

    # Convert transaction measures to numeric; invalid values become missing.
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="coerce")
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"], errors="coerce")

    # Remove rows that cannot be tied to an invoice or a valid date.
    data = data.dropna(subset=["InvoiceNo", "InvoiceDate"])
    data["InvoiceNo"] = data["InvoiceNo"].astype(str).str.strip()
    data = data[data["InvoiceNo"].ne("")].copy()

    data["Description"] = (
        data["Description"].fillna("Unknown Product").astype(str).str.strip()
    )
    data.loc[data["Description"].eq(""), "Description"] = "Unknown Product"

    data["Country"] = (
        data["Country"].fillna("Unknown Country").astype(str).str.strip()
    )
    data.loc[data["Country"].eq(""), "Country"] = "Unknown Country"

    data["IsCancelled"] = data["InvoiceNo"].str.upper().str.startswith("C")

    returns = data[
        data["Quantity"].lt(0) | data["IsCancelled"]
    ].copy()

    sales = data[
        (~data["IsCancelled"])
        & data["Quantity"].gt(0)
        & data["UnitPrice"].gt(0)
    ].copy()

    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]

    # Customer identifiers are numeric in the source dataset. Invalid or
    # fractional IDs are treated as unidentified rather than crashing.
    customer_ids = pd.to_numeric(sales["CustomerID"], errors="coerce")
    customer_ids = customer_ids.where(
        customer_ids.isna() | (customer_ids % 1 == 0)
    )
    sales["CustomerID"] = customer_ids.astype("Int64")

    return sales, returns
