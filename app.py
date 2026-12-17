
import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Nassau Candy Analytics",
    page_icon="🍬",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("nassau_candy_streamlit_data.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df

df = load_data()

# Dashboard heading
st.title("🍬 Nassau Candy Distributor")
st.subheader("Factory-to-Customer Shipping Route Efficiency Analysis")
st.caption("Interactive Business Intelligence Dashboard")

# Sidebar filters
st.sidebar.title("Dashboard Filters")

factories = st.sidebar.multiselect(
    "Select Factory",
    sorted(df["Factory"].dropna().unique()),
    default=sorted(df["Factory"].dropna().unique())
)

shipping_modes = st.sidebar.multiselect(
    "Select Shipping Mode",
    sorted(df["Ship Mode"].dropna().unique()),
    default=sorted(df["Ship Mode"].dropna().unique())
)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered = df[
    df["Factory"].isin(factories) &
    df["Ship Mode"].isin(shipping_modes)
].copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (filtered["Order Date"].dt.date >= start_date) &
        (filtered["Order Date"].dt.date <= end_date)
    ]

if filtered.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# KPI calculations
total_orders = filtered["Order ID"].nunique()
total_sales = filtered["Sales"].sum()
total_customers = filtered["Customer ID"].nunique()
avg_lead_time = filtered["Shipping_Lead_Time"].mean()

long_orders = filtered.loc[
    filtered["Shipping_Lead_Time"] > 1300,
    "Order ID"
].nunique()

long_percentage = (
    long_orders / total_orders * 100 if total_orders else 0
)

total_units = filtered["Units"].sum()

# KPI cards
st.markdown("### 📊 Business Overview")

c1, c2, c3 = st.columns(3)
c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Total Sales", f"${total_sales:,.2f}")
c3.metric("Total Customers", f"{total_customers:,}")

c4, c5, c6 = st.columns(3)
c4.metric("Average Lead Time", f"{avg_lead_time:,.2f} days")
c5.metric("Long Interval Orders", f"{long_orders:,}")
c6.metric("Long Interval %", f"{long_percentage:.2f}%")

st.divider()

# Factory-wise order analysis
st.markdown("### 🏭 Factory-wise Total Orders")

factory_orders = (
    filtered.groupby("Factory")["Order ID"]
    .nunique()
    .reset_index(name="Total Orders")
    .sort_values("Total Orders", ascending=False)
)

chart1 = alt.Chart(factory_orders).mark_bar(
    cornerRadiusEnd=5
).encode(
    x=alt.X("Factory:N", sort="-y", title="Factory"),
    y=alt.Y("Total Orders:Q", title="Total Orders"),
    tooltip=["Factory", "Total Orders"]
).properties(height=350)

st.altair_chart(chart1, use_container_width=True)

# Factory-wise average lead time
st.markdown("### ⏱️ Factory-wise Average Lead Time")

factory_lead = (
    filtered.groupby("Factory")["Shipping_Lead_Time"]
    .mean()
    .reset_index(name="Average Lead Time")
)

chart2 = alt.Chart(factory_lead).mark_bar(
    cornerRadiusEnd=5
).encode(
    x=alt.X("Factory:N", sort="-y", title="Factory"),
    y=alt.Y("Average Lead Time:Q", title="Average Lead Time (Days)"),
    tooltip=["Factory", "Average Lead Time"]
).properties(height=350)

st.altair_chart(chart2, use_container_width=True)

st.divider()

# Shipping mode distribution
st.markdown("### 🚚 Shipping Mode Distribution")

shipping_data = (
    filtered.groupby("Ship Mode")["Order ID"]
    .nunique()
    .reset_index(name="Total Orders")
)

chart3 = alt.Chart(shipping_data).mark_arc(
    innerRadius=65
).encode(
    theta=alt.Theta("Total Orders:Q"),
    color=alt.Color("Ship Mode:N", title="Shipping Mode"),
    tooltip=["Ship Mode", "Total Orders"]
).properties(height=350)

st.altair_chart(chart3, use_container_width=True)

# State-wise long interval analysis
st.markdown("### 📍 State-wise Long Interval Analysis")

long_data = filtered[
    filtered["Shipping_Lead_Time"] > 1300
]

state_data = (
    long_data.groupby("State/Province")["Order ID"]
    .nunique()
    .reset_index(name="Long Interval Orders")
    .sort_values("Long Interval Orders", ascending=False)
    .head(15)
)

chart4 = alt.Chart(state_data).mark_bar(
    cornerRadiusEnd=4
).encode(
    x=alt.X("Long Interval Orders:Q"),
    y=alt.Y(
        "State/Province:N",
        sort="-x",
        title="State"
    ),
    tooltip=["State/Province", "Long Interval Orders"]
).properties(height=450)

st.altair_chart(chart4, use_container_width=True)

st.divider()

# Monthly order trend
st.markdown("### 📈 Monthly Order Trend")

monthly_data = filtered.copy()
monthly_data["Month"] = (
    monthly_data["Order Date"].dt.to_period("M").dt.to_timestamp()
)

monthly_data = (
    monthly_data.groupby("Month")["Order ID"]
    .nunique()
    .reset_index(name="Total Orders")
)

chart5 = alt.Chart(monthly_data).mark_line(
    point=True,
    strokeWidth=3
).encode(
    x=alt.X("Month:T", title="Month"),
    y=alt.Y("Total Orders:Q", title="Total Orders"),
    tooltip=[
        alt.Tooltip("Month:T", format="%b %Y"),
        "Total Orders"
    ]
).properties(height=350)

st.altair_chart(chart5, use_container_width=True)

# Dataset preview
st.divider()
st.markdown("### 📋 Dataset Preview")
st.caption(f"Showing {len(filtered):,} filtered records")

st.dataframe(
    filtered,
    use_container_width=True,
    height=350
)

# Data quality note
st.info(
    "Data Quality Note: The dataset contains order dates from "
    "2024–2025 and shipping dates from 2026–2030. "
    "Lead-time values are dataset-based analytical results, "
    "not verified real-world delivery performance."
)

st.caption("Developed using Python | SQL | Databricks | Streamlit")
