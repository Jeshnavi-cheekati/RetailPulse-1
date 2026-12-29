
import plotly.express as px


# ==========================================
# RETAILPULSE VISUAL DESIGN
# ==========================================

CHART_TEMPLATE = "plotly_white"

CHART_COLORS = [
    "#B96545",  # Terracotta
    "#777B50",  # Muted olive
    "#914B38",  # Burnt clay
    "#C99A78",  # Warm sandstone
    "#A7A184"   # Soft olive stone
]

BACKGROUND_COLOR = "#F6F1E8"
PLOT_COLOR = "#F6F1E8"
TEXT_COLOR = "#292722"
MUTED_COLOR = "#777166"
GOLD_COLOR = "#B96545"


# ==========================================
# COMMON CHART STYLING
# ==========================================

def style_chart(fig):

    fig.update_layout(
        template=CHART_TEMPLATE,

        paper_bgcolor=BACKGROUND_COLOR,
        plot_bgcolor=PLOT_COLOR,

        font=dict(
            family="DM Sans, Segoe UI, sans-serif",
            color=TEXT_COLOR,
            size=12
        ),

        title_font=dict(
            family="DM Sans, Segoe UI, sans-serif",
            color=GOLD_COLOR,
            size=19
        ),

        colorway=CHART_COLORS,

        hoverlabel=dict(
            bgcolor="#302821",
            font_color="#F6F1E8",
            bordercolor="#B96545"
        ),

        legend=dict(
            font=dict(color=TEXT_COLOR),
            bgcolor="rgba(0,0,0,0)"
        ),

        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),

        title_x=0.02
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E4D9C9",
        zerolinecolor="#C9BBA8",
        linecolor="#D6C8B5",
        tickfont=dict(color=MUTED_COLOR),
        title_font=dict(color=TEXT_COLOR)
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E4D9C9",
        zerolinecolor="#C9BBA8",
        linecolor="#D6C8B5",
        tickfont=dict(color=MUTED_COLOR),
        title_font=dict(color=TEXT_COLOR)
    )

    return fig


def empty_chart(message):

    fig = px.scatter(
        title=message,
        template=CHART_TEMPLATE
    )

    fig.update_layout(
        paper_bgcolor=BACKGROUND_COLOR,
        plot_bgcolor=PLOT_COLOR,
        font_color=TEXT_COLOR,
        title_font_color=GOLD_COLOR
    )

    return fig


# ==========================================
# PHASE 1: MONTHLY REVENUE
# ==========================================

def monthly_sales_chart(data):

    if data.empty:
        return empty_chart("No Monthly Revenue Data Available")

    fig = px.line(
        data,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "Month": "Month",
            "Revenue": "Revenue (£)"
        },
        color_discrete_sequence=[GOLD_COLOR]
    )

    fig.update_traces(
        line=dict(
            color=GOLD_COLOR,
            width=3
        ),
        marker=dict(
            size=8,
            color=GOLD_COLOR,
            line=dict(
                color=TEXT_COLOR,
                width=1
            )
        ),
        hovertemplate=(
            "Month: %{x}<br>"
            "Revenue: £%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        hovermode="x unified",
        yaxis_title="Revenue (£)"
    )

    return style_chart(fig)


# ==========================================
# PHASE 1: TOP PRODUCTS
# ==========================================

def top_products_chart(data):

    if data.empty:
        return empty_chart("No Product Revenue Data Available")

    chart_data = data.sort_values(
        "Revenue",
        ascending=True
    )

    fig = px.bar(
        chart_data,
        x="Revenue",
        y="Description",
        orientation="h",
        title="Top Products by Revenue",
        labels={
            "Revenue": "Revenue (£)",
            "Description": "Product"
        },
        color_discrete_sequence=[GOLD_COLOR]
    )

    fig.update_traces(
        marker_line_color="#914B38",
        marker_line_width=0.5,
        hovertemplate=(
            "Product: %{y}<br>"
            "Revenue: £%{x:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        yaxis_title="Product",
        xaxis_title="Revenue (£)"
    )

    return style_chart(fig)


# ==========================================
# PHASE 1: COUNTRY SALES
# ==========================================

def country_sales_chart(data):

    if data.empty:
        return empty_chart("No Country Revenue Data Available")

    chart_data = data.sort_values(
        "Revenue",
        ascending=True
    )

    fig = px.bar(
        chart_data,
        x="Revenue",
        y="Country",
        orientation="h",
        title="Revenue by Country",
        labels={
            "Revenue": "Revenue (£)",
            "Country": "Country"
        },
        color_discrete_sequence=[GOLD_COLOR]
    )

    fig.update_traces(
        marker_line_color="#914B38",
        marker_line_width=0.5,
        hovertemplate=(
            "Country: %{y}<br>"
            "Revenue: £%{x:,.2f}"
            "<extra></extra>"
        )
    )

    return style_chart(fig)


# ==========================================
# PHASE 1: COUNTRY REVENUE DISTRIBUTION
# ==========================================

def country_pie_chart(data):

    if data.empty:
        return empty_chart("No Country Distribution Data Available")

    fig = px.pie(
        data,
        names="Country",
        values="Revenue",
        title="Revenue Distribution by Country",
        hole=0.55,
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(
            line=dict(
                color="#F6F1E8",
                width=2
            )
        ),
        hovertemplate=(
            "Country: %{label}<br>"
            "Revenue: £%{value:,.2f}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        showlegend=True
    )

    return style_chart(fig)


# ==========================================
# PHASE 1: MONTHLY GROWTH
# ==========================================

def monthly_growth_chart(data):

    if data.empty:
        return empty_chart("No Monthly Growth Data Available")

    chart_data = data.dropna(
        subset=["MoM Growth (%)"]
    ).copy()

    if chart_data.empty:
        return empty_chart("Not Enough Data for MoM Comparison")

    bar_colors = [
        GOLD_COLOR if value >= 0 else "#914B38"
        for value in chart_data["MoM Growth (%)"]
    ]

    fig = px.bar(
        chart_data,
        x="Month",
        y="MoM Growth (%)",
        title="Month-over-Month Revenue Growth",
        labels={
            "Month": "Month",
            "MoM Growth (%)": "Revenue Growth (%)"
        },
        text="MoM Growth (%)"
    )

    fig.update_traces(
        marker_color=bar_colors,
        texttemplate="%{text:.2f}%",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "Month: %{x}<br>"
            "Growth: %{y:.2f}%"
            "<extra></extra>"
        )
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color=TEXT_COLOR,
        opacity=0.5
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Growth (%)"
    )

    return style_chart(fig)


# ==========================================
# PHASE 2.1: REVENUE FORECAST
# ==========================================

def revenue_forecast_chart(data):

    if data.empty:
        return empty_chart("Forecast Data Unavailable")

    fig = px.line(
        data,
        x="Month",
        y=[
            "Actual Revenue",
            "Forecast Revenue"
        ],
        markers=True,
        title="Historical Revenue and Future Forecast",
        labels={
            "value": "Revenue (£)",
            "Month": "Month",
            "variable": "Revenue Type"
        },
        color_discrete_map={
            "Actual Revenue": GOLD_COLOR,
            "Forecast Revenue": "#777B50"
        }
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7)
    )

    fig.update_layout(
        hovermode="x unified",
        yaxis_title="Revenue (£)"
    )

    return style_chart(fig)


# ==========================================
# PHASE 2.2: RFM SEGMENTATION
# ==========================================

def rfm_segment_chart(data):

    if data.empty:
        return empty_chart("No Customer Segment Data")

    fig = px.bar(
        data,
        x="Segment",
        y="Customers",
        color="Segment",
        title="Customer Segmentation",
        text="Customers",
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Customer Segment",
        yaxis_title="Number of Customers"
    )

    return style_chart(fig)


# ==========================================
# PHASE 2.3: PRODUCT PERFORMANCE
# ==========================================

def product_performance_chart(data):

    if data.empty:
        return empty_chart("No Product Performance Data")

    top_products = data.head(10).sort_values(
        "Revenue",
        ascending=True
    )

    fig = px.bar(
        top_products,
        x="Revenue",
        y="Product",
        orientation="h",
        color="Performance",
        title="Top 10 Products by Revenue",
        labels={
            "Revenue": "Revenue (£)",
            "Product": "Product"
        },
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        marker_line_color="#D6C8B5",
        marker_line_width=0.5
    )

    fig.update_layout(
        xaxis_title="Revenue (£)",
        yaxis_title="Product"
    )

    return style_chart(fig)


# ==========================================
# PHASE 2.4: SEASONALITY
# ==========================================

def seasonality_chart(data):

    if data.empty:
        return empty_chart("No Seasonality Data")

    fig = px.bar(
        data,
        x="Month",
        y="Average_Revenue",
        title="Average Monthly Revenue by Season",
        labels={
            "Month": "Month",
            "Average_Revenue": "Average Revenue (£)"
        },
        text_auto=".2s",
        color_discrete_sequence=[GOLD_COLOR]
    )

    fig.update_traces(
        marker_line_color="#914B38",
        marker_line_width=0.5,
        hovertemplate=(
            "Month: %{x}<br>"
            "Average Revenue: £%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Average Revenue (£)"
    )

    return style_chart(fig)
