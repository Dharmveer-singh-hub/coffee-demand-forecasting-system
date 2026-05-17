import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(
    page_title="Coffee Forecast Dashboard",
    layout="wide"
)

# Title
st.title("Afficionado Coffee Forecasting Dashboard")

# Load dataset
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "coffee_sales.csv"

df = pd.read_csv(file_path)
# Create revenue column
df['revenue'] = df['transaction_qty'] * df['unit_price']

# Convert transaction time
df['transaction_time'] = pd.to_datetime(
    df['transaction_time'],
    format='%H:%M:%S'
)

# Extract hour
df['hour'] = df['transaction_time'].dt.hour

# Sidebar
store = st.sidebar.selectbox(
    "Select Store",
    df['store_location'].unique()
)

# Filter data
filtered_df = df[df['store_location'] == store]

# KPI Calculations
total_revenue = filtered_df['revenue'].sum()
total_orders = filtered_df['transaction_id'].count()
avg_order = filtered_df['revenue'].mean()

# KPI Cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_revenue:.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Average Order Value", f"${avg_order:.2f}")

# Revenue Trend
st.subheader("Revenue Trend")
# Group revenue by hour
revenue_trend = filtered_df.groupby(
    "hour"
)["revenue"].sum().reset_index()

# Create clean line chart
fig = px.line(
    revenue_trend,
    x="hour",
    y="revenue",
    markers=True,
    title="Hourly Revenue Trend"
)

# Better layout
fig.update_layout(
    xaxis_title="Hour of Day",
    yaxis_title="Revenue",
    template="plotly_dark"
)

st.plotly_chart(fig, width='stretch')

# Hourly Demand
st.subheader("Hourly Demand")
hourly_sales = filtered_df.groupby(
    "hour"
)["revenue"].sum().reset_index()

fig2 = px.bar(
    hourly_sales,
   x="hour",    
    y="revenue",
    title="Hourly Revenue"
)
st.plotly_chart(fig2, width='stretch')