import os
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import altair as alt

# Page config
st.set_page_config(
    page_title="E-Commerce Sales Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header { font-size: 2.2rem; font-weight: 700; color: #1E3A8A; margin-bottom: 0rem; }
    .sub-header { font-size: 1rem; color: #4B5563; margin-bottom: 1.5rem; }
    .kpi-card { background-color: #F3F4F6; padding: 1rem; border-radius: 8px; border-left: 4px solid #1E3A8A; }
    .kpi-title { font-size: 0.85rem; color: #6B7280; font-weight: 600; text-transform: uppercase; }
    .kpi-value { font-size: 1.6rem; font-weight: 700; color: #111827; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    csv_path = "data/cleaned/superstore_cleaned.csv"
    forecast_path = "reports/forecast_results.csv"
    if not os.path.exists(csv_path):
        csv_path = "../data/cleaned/superstore_cleaned.csv"
        forecast_path = "../reports/forecast_results.csv"
    
    df = pd.read_csv(csv_path)
    df['order_date'] = pd.to_datetime(df['order_date'])
    forecast_df = pd.read_csv(forecast_path) if os.path.exists(forecast_path) else None
    return df, forecast_df

df_raw, forecast_df = load_data()

# Sidebar Navigation & Filters
st.sidebar.title("📌 Dashboard Navigation")
page = st.sidebar.radio(
    "Select Page:",
    ["Page 1 — Executive Overview", "Page 2 — Sales & Product Performance", "Page 3 — Customer & Geography", "Page 4 — Sales Forecast & Trends"]
)

st.sidebar.markdown("---")
st.sidebar.title("🎛️ Global Slicers")

# Year Filter
years = sorted(df_raw['order_year'].unique().tolist())
selected_years = st.sidebar.multiselect("Select Year(s):", years, default=years)

# Market Filter
markets = sorted(df_raw['market'].unique().tolist())
selected_markets = st.sidebar.multiselect("Select Market(s):", markets, default=markets)

# Category Filter
categories = sorted(df_raw['category'].unique().tolist())
selected_categories = st.sidebar.multiselect("Select Category:", categories, default=categories)

# Filter Data
df = df_raw[
    (df_raw['order_year'].isin(selected_years)) &
    (df_raw['market'].isin(selected_markets)) &
    (df_raw['category'].isin(selected_categories))
]

# Calculate Global KPIs
total_sales = df['sales'].sum()
total_profit = df['profit'].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
total_orders = df['order_id'].nunique()
total_customers = df['customer_name'].nunique()

# Header
st.markdown('<p class="main-header">E-Commerce Sales Intelligence Portfolio Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Global Superstore Analytics (2011 – 2014)</p>', unsafe_allow_html=True)

# Top KPI Banner
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Total Sales", f"${total_sales:,.0f}")
with col2:
    st.metric("Total Profit", f"${total_profit:,.0f}")
with col3:
    st.metric("Profit Margin", f"{profit_margin:.2f}%")
with col4:
    st.metric("Total Orders", f"{total_orders:,}")
with col5:
    st.metric("Unique Customers", f"{total_customers:,}")

st.markdown("---")

# ===============================================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ===============================================================================
if page == "Page 1 — Executive Overview":
    st.subheader("📈 Executive Performance Summary")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### Monthly Sales & Profit Dynamics")
        monthly = df.groupby('year_month').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
        
        chart_data = monthly.melt(id_vars=['year_month'], value_vars=['sales', 'profit'], var_name='Metric', value_name='Amount')
        chart = alt.Chart(chart_data).mark_line(point=True).encode(
            x=alt.X('year_month:N', title='Year-Month'),
            y=alt.Y('Amount:Q', title='Amount ($)'),
            color=alt.Color('Metric:N', scale=alt.Scale(domain=['sales', 'profit'], range=['#1E3A8A', '#10B981'])),
            tooltip=['year_month', 'Metric', alt.Tooltip('Amount:Q', format="$,.2f")]
        ).properties(height=380)
        st.altair_chart(chart, use_container_width=True)

    with col_right:
        st.markdown("### Revenue by Category")
        cat_df = df.groupby('category').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
        donut = alt.Chart(cat_df).mark_arc(innerRadius=50).encode(
            theta=alt.Theta(field="sales", type="quantitative"),
            color=alt.Color(field="category", type="nominal"),
            tooltip=['category', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f")]
        ).properties(height=380)
        st.altair_chart(donut, use_container_width=True)

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.markdown("### Regional Revenue Contribution")
        reg_df = df.groupby('region').agg({'sales': 'sum', 'profit': 'sum'}).reset_index().sort_values('sales', ascending=False)
        bar_reg = alt.Chart(reg_df).mark_bar().encode(
            x=alt.X('sales:Q', title='Total Sales ($)'),
            y=alt.Y('region:N', sort='-x', title='Region'),
            color=alt.value('#1E3A8A'),
            tooltip=['region', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f")]
        ).properties(height=300)
        st.altair_chart(bar_reg, use_container_width=True)

    with col_m2:
        st.markdown("### Market Profitability Comparison")
        mkt_df = df.groupby('market').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
        mkt_df['margin_pct'] = (mkt_df['profit'] / mkt_df['sales']) * 100
        bar_mkt = alt.Chart(mkt_df).mark_bar().encode(
            x=alt.X('market:N', title='Market'),
            y=alt.Y('margin_pct:Q', title='Profit Margin (%)'),
            color=alt.condition(
                alt.datum.margin_pct > 10,
                alt.value('#10B981'),
                alt.value('#EF4444')
            ),
            tooltip=['market', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f"), alt.Tooltip('margin_pct:Q', format=".2f")]
        ).properties(height=300)
        st.altair_chart(bar_mkt, use_container_width=True)

# ===============================================================================
# PAGE 2: SALES & PRODUCT PERFORMANCE
# ===============================================================================
elif page == "Page 2 — Sales & Product Performance":
    st.subheader("🛍️ Category & Product Profitability Drilldown")
    
    col_p1, col_p2 = st.columns(2)
    
    with col_p1:
        st.markdown("### Sub-Category Sales & Profitability")
        sub_df = df.groupby(['category', 'sub_category']).agg({'sales': 'sum', 'profit': 'sum'}).reset_index().sort_values('sales', ascending=False)
        sub_chart = alt.Chart(sub_df).mark_bar().encode(
            x=alt.X('sales:Q', title='Sales ($)'),
            y=alt.Y('sub_category:N', sort='-x', title='Sub-Category'),
            color=alt.Color('category:N'),
            tooltip=['category', 'sub_category', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f")]
        ).properties(height=450)
        st.altair_chart(sub_chart, use_container_width=True)

    with col_p2:
        st.markdown("### Discount Impact Tier Analysis")
        df['disc_tier'] = pd.cut(df['discount'], bins=[-0.01, 0, 0.1, 0.2, 0.4, 1.0], labels=['0%', '1-10%', '11-20%', '21-40%', '>40%'])
        disc_df = df.groupby('disc_tier', observed=False).agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
        disc_df['margin_pct'] = (disc_df['profit'] / disc_df['sales']) * 100
        
        disc_chart = alt.Chart(disc_df).mark_bar().encode(
            x=alt.X('disc_tier:N', title='Discount Tier'),
            y=alt.Y('profit:Q', title='Total Profit ($)'),
            color=alt.condition(alt.datum.profit >= 0, alt.value('#10B981'), alt.value('#EF4444')),
            tooltip=['disc_tier', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f"), alt.Tooltip('margin_pct:Q', format=".2f")]
        ).properties(height=450)
        st.altair_chart(disc_chart, use_container_width=True)

    st.markdown("### ⚠️ Top 10 Unprofitable Products (Profit Leak Warning)")
    unprofit = df.groupby(['product_name', 'category', 'sub_category']).agg(
        total_sales=('sales', 'sum'),
        total_profit=('profit', 'sum'),
        avg_discount=('discount', 'mean')
    ).reset_index().sort_values('total_profit', ascending=True).head(10)
    
    st.dataframe(
        unprofit.style.format({
            'total_sales': '${:,.2f}',
            'total_profit': '${:,.2f}',
            'avg_discount': '{:.2%}'
        }),
        use_container_width=True
    )

# ===============================================================================
# PAGE 3: CUSTOMER & GEOGRAPHY
# ===============================================================================
elif page == "Page 3 — Customer & Geography":
    st.subheader("👥 Customer Segments & Geographic Intelligence")
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("### Customer Segment Contribution")
        seg_df = df.groupby('segment').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
        seg_chart = alt.Chart(seg_df).mark_bar().encode(
            x=alt.X('segment:N', title='Segment'),
            y=alt.Y('sales:Q', title='Sales ($)'),
            color=alt.Color('segment:N'),
            tooltip=['segment', alt.Tooltip('sales:Q', format="$,.0f"), alt.Tooltip('profit:Q', format="$,.0f")]
        ).properties(height=350)
        st.altair_chart(seg_chart, use_container_width=True)

    with col_c2:
        st.markdown("### Shipping Mode Efficiency")
        ship_df = df.groupby('ship_mode').agg(
            avg_days=('shipping_days', 'mean'),
            total_shipping_cost=('shipping_cost', 'sum'),
            total_orders=('order_id', 'nunique')
        ).reset_index()
        
        ship_chart = alt.Chart(ship_df).mark_bar().encode(
            x=alt.X('ship_mode:N', title='Ship Mode'),
            y=alt.Y('avg_days:Q', title='Avg Delivery Days'),
            color=alt.value('#1E3A8A'),
            tooltip=['ship_mode', alt.Tooltip('avg_days:Q', format=".1f"), alt.Tooltip('total_shipping_cost:Q', format="$,.0f")]
        ).properties(height=350)
        st.altair_chart(ship_chart, use_container_width=True)

    st.markdown("### 🏆 Top 15 Highest Value Customers (RFM Spend Ranking)")
    cust_rfm = df.groupby(['customer_name', 'segment']).agg(
        orders_count=('order_id', 'nunique'),
        items_purchased=('quantity', 'sum'),
        total_spend=('sales', 'sum'),
        total_profit=('profit', 'sum')
    ).reset_index().sort_values('total_spend', ascending=False).head(15)
    
    st.dataframe(
        cust_rfm.style.format({
            'total_spend': '${:,.2f}',
            'total_profit': '${:,.2f}',
            'orders_count': '{:,}',
            'items_purchased': '{:,}'
        }),
        use_container_width=True
    )

# ===============================================================================
# PAGE 4: FORECAST & TRENDS
# ===============================================================================
elif page == "Page 4 — Sales Forecast & Trends":
    st.subheader("🔮 12-Month Sales Forecasting & Trend Projections")
    
    if forecast_df is not None:
        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1:
            st.metric("Model Architecture", "Holt-Winters ES")
        with col_f2:
            st.metric("Forecast Accuracy (MAPE)", "10.60%")
        with col_f3:
            st.metric("2015 Projected Sales", "$4,295,142")

        st.markdown("### Historical Sales (2011-2014) vs. Projected Forecast (2015)")
        
        line_chart = alt.Chart(forecast_df).mark_line(point=True).encode(
            x=alt.X('year_month:N', title='Year-Month'),
            y=alt.Y('actual_sales:Q', title='Sales ($)'),
            color=alt.Color('type:N', scale=alt.Scale(domain=['Historical Actual', 'Forecast (2015)'], range=['#1E3A8A', '#F59E0B'])),
            strokeDash=alt.condition(alt.datum.type == 'Forecast (2015)', alt.value([5, 5]), alt.value([0])),
            tooltip=['year_month', 'type', alt.Tooltip('actual_sales:Q', format="$,.2f")]
        ).properties(height=450)
        
        st.altair_chart(line_chart, use_container_width=True)

        st.markdown("### Monthly Projection Breakdown (2015)")
        st.dataframe(
            forecast_df[forecast_df['type'] == 'Forecast (2015)'].style.format({'actual_sales': '${:,.2f}'}),
            use_container_width=True
        )
    else:
        st.warning("Forecast data not found. Run python/forecasting.py first.")

st.markdown("---")
st.markdown("Designed with ❤️ by Senior Data Analyst — Data Intelligence Portfolio Project")
