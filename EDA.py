import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="E-Commerce Insight Dashboard",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.title("🛒 E-Commerce Insight Dashboard")
st.markdown("Interactive Sales & Order Analytics Dashboard")

# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv("cleaned_ecommerce_data.csv")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("📌 Dashboard Filters")

# Year Filter
selected_year = st.sidebar.multiselect(
    "Select Year",
    options=df['Year'].unique(),
    default=df['Year'].unique()
)

# Region Filter
selected_region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

# Category Filter
selected_category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# -----------------------------
# FILTER DATA
# -----------------------------
filtered_df = df[
    (df['Year'].isin(selected_year)) &
    (df['Region'].isin(selected_region)) &
    (df['Category'].isin(selected_category))
]

# -----------------------------
# KPI CALCULATIONS
# -----------------------------
total_sales = int(filtered_df['Sales'].sum())
total_profit = int(filtered_df['Profit'].sum())
total_orders = filtered_df['Order ID'].nunique()
avg_order_value = round(total_sales / total_orders, 2)

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹{total_sales:,}")
col2.metric("📈 Total Profit", f"₹{total_profit:,}")
col3.metric("📦 Total Orders", total_orders)
col4.metric("🧾 Avg Order Value", f"₹{avg_order_value}")

st.markdown("---")

# -----------------------------
# MONTHLY SALES TREND
# -----------------------------
monthly_sales = filtered_df.groupby('Month')['Sales'].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x='Month',
    y='Sales',
    markers=True,
    title='📅 Monthly Sales Trend'
)

st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# REGION-WISE SALES
# -----------------------------
region_sales = filtered_df.groupby('Region')['Sales'].sum().reset_index()

fig2 = px.bar(
    region_sales,
    x='Region',
    y='Sales',
    color='Sales',
    title='🌍 Region-wise Sales'
)

st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# CATEGORY-WISE SALES
# -----------------------------
category_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()

fig3 = px.pie(
    category_sales,
    names='Category',
    values='Sales',
    title='🛍️ Category-wise Sales Distribution'
)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# TOP SELLING PRODUCTS
# -----------------------------
top_products = filtered_df.groupby(
    'Product Name'
)['Sales'].sum().reset_index()

top_products = top_products.sort_values(
    by='Sales',
    ascending=False
).head(10)

fig4 = px.bar(
    top_products,
    x='Sales',
    y='Product Name',
    orientation='h',
    title='🔥 Top 10 Selling Products'
)

st.plotly_chart(fig4, use_container_width=True)

# -----------------------------
# PAYMENT MODE ANALYSIS
# -----------------------------
payment_analysis = filtered_df.groupby(
    'Payment Mode'
)['Sales'].sum().reset_index()

fig5 = px.bar(
    payment_analysis,
    x='Payment Mode',
    y='Sales',
    color='Sales',
    title='💳 Payment Mode Analysis'
)

st.plotly_chart(fig5, use_container_width=True)

# -----------------------------
# PROFIT BY CATEGORY
# -----------------------------
profit_category = filtered_df.groupby(
    'Category'
)['Profit'].sum().reset_index()

fig6 = px.bar(
    profit_category,
    x='Category',
    y='Profit',
    color='Profit',
    title='📊 Profit by Category'
)

st.plotly_chart(fig6, use_container_width=True)

# -----------------------------
# TOP CUSTOMERS
# -----------------------------
top_customers = filtered_df.groupby(
    'Customer Name'
)['Sales'].sum().reset_index()

top_customers = top_customers.sort_values(
    by='Sales',
    ascending=False
).head(10)

fig7 = px.bar(
    top_customers,
    x='Sales',
    y='Customer Name',
    orientation='h',
    title='👤 Top Customers'
)

st.plotly_chart(fig7, use_container_width=True)

# -----------------------------
# DATA TABLE
# -----------------------------
st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df.head(20))

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.markdown("✅ E-Commerce Insight Dashboard using Python & Streamlit")