import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #050816;
    color: white;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* HEADINGS ON DARK BG */
.main-title,
.subtitle,
h1,
h2,
h3,
label,
p {
    color: white !important;
}

/* WHITE CARDS */
.metric-card,
.chart-card,
.insight-card {
    background: white;
    border-radius: 22px;
    padding: 24px;
    border: 1px solid #E5E7EB;
}

/* TEXT INSIDE WHITE CARDS */
.metric-card .metric-label,
.metric-card .metric-value,
.chart-card .card-title,
.insight-card,
.insight-card * {
    color: black !important;
}

/* BUTTON */
.stButton button {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 12px;
    height: 3rem;
    font-size: 18px;
}

/* REMOVE STREAMLIT */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

</style>
""", unsafe_allow_html=True)
# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_ecommerce_data.csv")

df = load_data()

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        <div class="logo-box">🛒</div>
        <div>
            <div class="logo-title">E-Commerce</div>
            <div class="logo-subtitle">Insight Dashboard</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">NAVIGATION</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "",
        ["Overview", "Products", "Prediction"]
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">FILTERS</div>',
        unsafe_allow_html=True
    )

    selected_year = st.selectbox(
        "Select Year",
        sorted(df["Year"].unique())
    )

# =========================================================
# FILTER DATA
# =========================================================

filtered_df = df[df["Year"] == selected_year]

# =========================================================
# HEADER
# =========================================================

col1, col2 = st.columns([5, 1])

with col1:

    st.markdown("""
    <div class="main-title">
        Good Morning! 👋
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="subtitle">
        Here's what's happening with your store today.
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.date_input(
        "",
        value=None,
        label_visibility="collapsed"
    )

# =========================================================
# KPI VALUES
# =========================================================

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
avg_order_value = total_sales / total_orders

# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "Overview":

    # KPI ROW

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Sales</div>
            <div class="metric-value">₹{total_sales/1000000:.2f}M</div>
            <div class="metric-growth">↗ 12.5% vs last year</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Profit</div>
            <div class="metric-value">₹{total_profit/1000000:.2f}M</div>
            <div class="metric-growth">↗ 8.7% vs last year</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Orders</div>
            <div class="metric-value">{total_orders}</div>
            <div class="metric-growth">↗ 5.4% vs last year</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Avg. Order Value</div>
            <div class="metric-value">₹{avg_order_value:,.0f}</div>
            <div class="metric-growth">↗ 6.2% vs last year</div>
        </div>
        """, unsafe_allow_html=True)

    # =====================================================
    # SALES TREND
    # =====================================================

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-title">
        Monthly Sales Trend
    </div>
    """, unsafe_allow_html=True)

    monthly_sales = (
        filtered_df.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=monthly_sales["Month"],
        y=monthly_sales["Sales"],
        mode='lines+markers',
        line=dict(color='#2563EB', width=4),
        marker=dict(size=8)
    ))

    fig.update_layout(
        height=420,
        plot_bgcolor='white',
        paper_bgcolor='white',
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(
            showgrid=False,
            title=""
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='#E5E7EB',
            zeroline=False,
            title=""
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # =====================================================
    # INSIGHTS SECTION
    # =====================================================

    col5, col6 = st.columns([3, 2])

    # LEFT
    with col5:

        st.markdown('<div class="chart-card">', unsafe_allow_html=True)

        st.markdown("""
        <div class="card-title">
            Top Insights
        </div>
        """, unsafe_allow_html=True)

        i1, i2, i3 = st.columns(3)

        top_category = (
            filtered_df.groupby("Category")["Sales"]
            .sum()
            .idxmax()
        )

        top_region = (
            filtered_df.groupby("Region")["Sales"]
            .sum()
            .idxmax()
        )

        top_payment = (
            filtered_df.groupby("Payment Mode")["Sales"]
            .sum()
            .idxmax()
        )

        with i1:
            st.markdown(f"""
            <div class="insight-card">
                <div class="insight-title">Top Category</div>
                <div class="insight-value">{top_category}</div>
            </div>
            """, unsafe_allow_html=True)

        with i2:
            st.markdown(f"""
            <div class="insight-card">
                <div class="insight-title">Top Region</div>
                <div class="insight-value">{top_region}</div>
            </div>
            """, unsafe_allow_html=True)

        with i3:
            st.markdown(f"""
            <div class="insight-card">
                <div class="insight-title">Top Payment</div>
                <div class="insight-value">{top_payment}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # RIGHT
    with col6:

        st.markdown('<div class="chart-card">', unsafe_allow_html=True)

        category_sales = (
            filtered_df.groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        donut = px.pie(
            category_sales,
            names='Category',
            values='Sales',
            hole=0.7
        )

        donut.update_traces(
            textinfo='none'
        )

        donut.update_layout(
            height=330,
            showlegend=True,
            paper_bgcolor='white',
            margin=dict(l=10, r=10, t=10, b=10)
        )

        st.plotly_chart(donut, use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# PRODUCTS PAGE
# =========================================================

elif page == "Products":

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-title">
        Top Selling Products
    </div>
    """, unsafe_allow_html=True)

    top_products = (
        filtered_df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig2 = px.bar(
        top_products,
        x="Sales",
        y="Product Name",
        orientation="h"
    )

    fig2.update_layout(
        height=600,
        plot_bgcolor='white',
        paper_bgcolor='white',
        yaxis_title="",
        xaxis_title=""
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# PREDICTION PAGE
# =========================================================

elif page == "Prediction":

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-title">
        Sales Prediction
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        month = st.slider("Month", 1, 12, 5)
        quantity = st.slider("Quantity", 1, 100, 20)

    with c2:
        discount = st.slider("Discount %", 0, 100, 10)
        profit = st.slider("Profit", 0, 10000, 500)

    predicted_sales = (
        quantity * 1200
        + profit * 0.4
        - discount * 150
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Predict Sales"):

        st.success(
            f"Predicted Sales: ₹{predicted_sales:,.2f}"
        )

    st.markdown('</div>', unsafe_allow_html=True)