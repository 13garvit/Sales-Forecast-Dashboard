import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from sklearn.linear_model import LinearRegression

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Sales Forecast Dashboard",
    layout="wide"
)

# --------------------------------------------------
# HELPER FUNCTION
# --------------------------------------------------

def format_number(num):
    if num >= 1_000_000_000:
        return f"${num/1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"${num/1_000_000:.2f}M"
    else:
        return f"${num:,.0f}"

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("📈 Sales Forecasting & Business Intelligence Dashboard")

st.write(
    "Interactive dashboard for analyzing sales trends and forecasting future revenue."
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

train = pd.read_csv("data/train.csv")

daily_sales = train.groupby("date")["sales"].sum().reset_index()

daily_sales["date"] = pd.to_datetime(daily_sales["date"])

monthly_sales = (
    daily_sales
    .set_index("date")
    .resample("ME")
    .sum()
)

# Remove incomplete final month
monthly_sales = monthly_sales.iloc[:-1]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("Dashboard Controls")

show_forecast = st.sidebar.checkbox(
    "Show Forecast",
    value=True
)

show_data = st.sidebar.checkbox(
    "Show Forecast Table",
    value=True
)

# --------------------------------------------------
# FORECAST MODEL
# --------------------------------------------------

forecast_df = monthly_sales.copy()

forecast_df["month_number"] = range(len(forecast_df))

X = forecast_df[["month_number"]]
y = forecast_df["sales"]

model = LinearRegression()
model.fit(X, y)

future_months = np.arange(
    len(forecast_df),
    len(forecast_df) + 12
).reshape(-1, 1)

predictions = model.predict(future_months)

last_date = forecast_df.index[-1]

future_dates = pd.date_range(
    start=last_date,
    periods=13,
    freq="ME"
)[1:]

future_df = pd.DataFrame({
    "date": future_dates,
    "forecast_sales": predictions
})

next_month_forecast = future_df["forecast_sales"].iloc[0]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

total_revenue = monthly_sales["sales"].sum()
avg_revenue = monthly_sales["sales"].mean()
max_revenue = monthly_sales["sales"].max()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Revenue",
        format_number(total_revenue)
    )

with col2:
    st.metric(
        "Average Monthly Revenue",
        format_number(avg_revenue)
    )

with col3:
    st.metric(
        "Highest Monthly Revenue",
        format_number(max_revenue)
    )

with col4:
    st.metric(
        "Next Month Forecast",
        format_number(next_month_forecast)
    )

# --------------------------------------------------
# HISTORICAL SALES CHART
# --------------------------------------------------

st.subheader("📊 Monthly Sales Trend")

historical_fig = px.line(
    monthly_sales.reset_index(),
    x="date",
    y="sales",
    title="Monthly Revenue Over Time"
)

st.plotly_chart(
    historical_fig,
    use_container_width=True
)

# --------------------------------------------------
# FORECAST CHART
# --------------------------------------------------

forecast_fig = px.line(
    future_df,
    x="date",
    y="forecast_sales",
    title="Predicted Revenue For Next 12 Months"
)

if show_forecast:

    st.subheader("🔮 12-Month Revenue Forecast")

    st.plotly_chart(
        forecast_fig,
        use_container_width=True
    )

# --------------------------------------------------
# FORECAST TABLE
# --------------------------------------------------

if show_data:

    st.subheader("📋 Forecast Data")

    st.dataframe(
        future_df,
        use_container_width=True
    )

# --------------------------------------------------
# DOWNLOAD BUTTON
# --------------------------------------------------

csv = future_df.to_csv(index=False)

st.download_button(
    label="📥 Download Forecast CSV",
    data=csv,
    file_name="sales_forecast.csv",
    mime="text/csv"
)

# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

st.subheader("📌 Business Insights")

growth = (
    (
        monthly_sales["sales"].iloc[-1]
        - monthly_sales["sales"].iloc[0]
    )
    /
    monthly_sales["sales"].iloc[0]
) * 100

st.success(
    f"Revenue increased by {growth:.1f}% during the observed period."
)

st.info(
    f"Average monthly revenue was {format_number(avg_revenue)}."
)

st.warning(
    f"Forecast suggests next month's revenue may reach approximately {format_number(next_month_forecast)}."
)