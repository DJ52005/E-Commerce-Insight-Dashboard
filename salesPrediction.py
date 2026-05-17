import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="E-Commerce Insight Dashboard",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🛒 E-Commerce Website Insight Dashboard")
st.markdown("### Sales • Orders • Products • Customers • Predictions")

# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv("cleaned_ecommerce_data.csv")

# =====================================================
# SIDEBAR FILTERS
# =====================================================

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

# Payment Mode Filter
selected_payment = st.sidebar.multiselect(
    "Select Payment Mode",
    options=df['Payment Mode'].unique(),
    default=df['Payment Mode'].unique()
)

# =====================================================
# FILTER DATA
# =====================================================

filtered_df = df[
    (df['Year'].isin(selected_year)) &
    (df['Region'].isin(selected_region)) &
    (df['Category'].isin(selected_category)) &
    (df['Payment Mode'].isin(selected_payment))
]

# =====================================================
# KPI CALCULATIONS
# =====================================================

total_sales = int(filtered_df['Sales'].sum())
total_profit = int(filtered_df['Profit'].sum())
total_orders = filtered_df['Order ID'].nunique()
average_order_value = round(total_sales / total_orders, 2)

# =====================================================
# KPI CARDS
# =====================================================

st.subheader("📊 Overall Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹{total_sales:,}")
col2.metric("📈 Total Profit", f"₹{total_profit:,}")
col3.metric("📦 Total Orders", total_orders)
col4.metric("🧾 Avg Order Value", f"₹{average_order_value}")

st.markdown("---")

# =====================================================
# MONTHLY SALES TREND
# =====================================================

st.subheader("📅 Monthly Sales Trend")

monthly_sales = filtered_df.groupby(
    'Month'
)['Sales'].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x='Month',
    y='Sales',
    markers=True,
    title='Monthly Sales Trend'
)
fig1.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black'),

    xaxis=dict(
        tickfont=dict(color='black'),
        title_font=dict(color='black')
    ),

    yaxis=dict(
        tickfont=dict(color='black'),
        title_font=dict(color='black')
    )
)
st.plotly_chart(fig1, use_container_width=True)

# =====================================================
# REGION-WISE SALES
# =====================================================

st.subheader("🌍 Region-wise Sales")

region_sales = filtered_df.groupby(
    'Region'
)['Sales'].sum().reset_index()

fig2 = px.bar(
    region_sales,
    x='Region',
    y='Sales',
    color='Sales',
    title='Region-wise Sales'
)
fig2.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black'),

    xaxis=dict(
        tickfont=dict(color='black')
    ),

    yaxis=dict(
        tickfont=dict(color='black')
    )
)
st.plotly_chart(fig2, use_container_width=True)

# =====================================================
# CATEGORY-WISE SALES DISTRIBUTION
# =====================================================

st.subheader("🛍️ Category-wise Sales Distribution")

category_sales = filtered_df.groupby(
    'Category'
)['Sales'].sum().reset_index()

fig3 = px.pie(
    category_sales,
    names='Category',
    values='Sales',
    title='Category-wise Sales'
)
fig3.update_layout(
    paper_bgcolor='white',
    font=dict(color='black'),

    legend=dict(
        font=dict(color='black')
    )
)
st.plotly_chart(fig3, use_container_width=True)

# =====================================================
# TOP SELLING PRODUCTS
# =====================================================

st.subheader("🔥 Top Selling Products")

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
    title='Top 10 Selling Products'
)
fig4.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black')
)
st.plotly_chart(fig4, use_container_width=True)

# =====================================================
# PAYMENT MODE ANALYSIS
# =====================================================

st.subheader("💳 Payment Mode Analysis")

payment_analysis = filtered_df.groupby(
    'Payment Mode'
)['Sales'].sum().reset_index()

fig5 = px.bar(
    payment_analysis,
    x='Payment Mode',
    y='Sales',
    color='Sales',
    title='Payment Mode Analysis'
)
fig5.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black')
)
st.plotly_chart(fig5, use_container_width=True)

# =====================================================
# PROFIT BY CATEGORY
# =====================================================

st.subheader("📈 Profit by Category")

profit_analysis = filtered_df.groupby(
    'Category'
)['Profit'].sum().reset_index()

fig6 = px.bar(
    profit_analysis,
    x='Category',
    y='Profit',
    color='Profit',
    title='Profit by Category'
)
fig6.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black')
)
st.plotly_chart(fig6, use_container_width=True)

# =====================================================
# TOP CUSTOMERS
# =====================================================

st.subheader("👤 Top Customers")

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
    title='Top Customers'
)
fig7.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black')
)
st.plotly_chart(fig7, use_container_width=True)

# =====================================================
# ORDER QUANTITY ANALYSIS
# =====================================================

st.subheader("📦 Quantity Ordered by Category")

quantity_analysis = filtered_df.groupby(
    'Category'
)['Quantity'].sum().reset_index()

fig8 = px.bar(
    quantity_analysis,
    x='Category',
    y='Quantity',
    color='Quantity',
    title='Quantity Ordered by Category'
)
fig8.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(color='black')
)
st.plotly_chart(fig8, use_container_width=True)

# =====================================================
# SALES PREDICTION MODULE
# =====================================================

st.markdown("---")
st.header("🚀 Sales Prediction Module")

# Features and Target
X = df[['Month', 'Quantity', 'Discount', 'Profit']]
y = df['Sales']

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model Training
model = LinearRegression()

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Error Calculation
error = mean_absolute_error(y_test, predictions)

st.subheader("📉 Model Performance")

st.write("Mean Absolute Error:", round(error, 2))

# =====================================================
# ACTUAL VS PREDICTED GRAPH
# =====================================================

prediction_df = pd.DataFrame({
    'Actual Sales': y_test.values,
    'Predicted Sales': predictions
})

fig9 = px.scatter(
    prediction_df,
    x='Actual Sales',
    y='Predicted Sales',
    title='Actual vs Predicted Sales'
)

st.plotly_chart(fig9, use_container_width=True)

# =====================================================
# FUTURE SALES PREDICTION
# =====================================================

st.subheader("🔮 Predict Future Sales")

month_input = st.number_input(
    "Enter Month",
    min_value=1,
    max_value=12,
    value=1
)

quantity_input = st.number_input(
    "Enter Quantity",
    min_value=1,
    max_value=100,
    value=5
)

discount_input = st.number_input(
    "Enter Discount",
    min_value=0,
    max_value=100,
    value=10
)

profit_input = st.number_input(
    "Enter Profit",
    min_value=0,
    max_value=10000,
    value=500
)

# Prediction Button
if st.button("Predict Sales"):

    prediction = model.predict([[
        month_input,
        quantity_input,
        discount_input,
        profit_input
    ]])

    st.success(
        f"Predicted Sales Value: ₹{round(prediction[0], 2)}"
    )

# =====================================================
# DATASET PREVIEW
# =====================================================

st.markdown("---")
st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df.head(20))

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")
st.markdown(
    "✅ Developed using Python, Streamlit, Plotly & Machine Learning"
)