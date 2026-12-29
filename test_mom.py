"""Quick smoke tests for RetailPulse core analytics.

Run from the project root:
    python test_mom.py
"""

import pandas as pd

from modules.analytics import monthly_growth_analysis
from modules.data_cleaning import clean_retail_data


def test_month_over_month_growth():
    sample_sales = pd.DataFrame({
        "InvoiceDate": pd.to_datetime([
            "2011-01-10", "2011-02-10", "2011-03-10", "2011-04-10"
        ]),
        "Revenue": [10000, 12000, 0, 500]
    })

    result = monthly_growth_analysis(sample_sales)

    assert result.loc[1, "MoM Growth (%)"] == 20.0
    assert result.loc[2, "MoM Growth (%)"] == -100.0
    assert pd.isna(result.loc[3, "MoM Growth (%)"])
    print("PASS: Month-over-month growth and zero-revenue handling")


def test_data_cleaning_handles_invalid_numeric_values():
    sample = pd.DataFrame({
        "InvoiceNo": ["1001", "1002", "C1003", "1004"],
        "StockCode": ["A", "B", "A", "C"],
        "Description": ["Item A", "Item B", "Item A", None],
        "Quantity": ["2", "invalid", "-1", "1"],
        "InvoiceDate": pd.to_datetime([
            "2011-01-10", "2011-01-11", "2011-01-12", "2011-01-13"
        ]),
        "UnitPrice": ["10", "5", "10", "4"],
        "CustomerID": ["1", "bad-id", "1", None],
        "Country": ["UK", "UK", "UK", None]
    })

    sales, returns = clean_retail_data(sample)

    assert len(sales) == 2
    assert len(returns) == 1
    assert sales["CustomerID"].isna().sum() == 1
    assert "Revenue" in sales.columns
    print("PASS: Cleaning handles malformed numeric and customer values")


if __name__ == "__main__":
    test_month_over_month_growth()
    test_data_cleaning_handles_invalid_numeric_values()
    print("All RetailPulse smoke tests passed.")
