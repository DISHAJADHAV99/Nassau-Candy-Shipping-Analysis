
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Nassau Candy Analytics",
    page_icon="🍬",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/nassau_candy_streamlit_data.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df

df = load_data()

# Dashboard title
st.title("🍬 Nassau Candy Distributor")
st.subheader("Factory-to-Customer Shipping Route Efficiency Analysis")

# KPI calculations
total_orders = df["Order ID"].nunique()
total_sales = df["Sales"].sum()
avg_lead_time = df["Shipping_Lead_Time"].mean()
long_intervals = df.loc[
    df["Shipping_Lead_Time"] > 1300, "Order ID"
].nunique()

delay_percentage = (
    long_intervals / total_orders * 100 if total_orders else 0
)

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Total Sales", f"${total_sales:,.2f}")
c3.metric("Average Lead Time", f"{avg_lead_time:,.2f} days")
c4.metric("Long Interval %", f"{delay_percentage:.2f}%")

# Data preview
st.subheader("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)
