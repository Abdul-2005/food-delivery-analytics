import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
import os

# Set page config
st.set_page_config(
    page_title='Food Delivery Analytics',
    page_icon='🍔',
    layout='wide',
    initial_sidebar_state='expanded'
)

# Custom CSS for Premium Dark Theme and Glassmorphism
def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, p, input, select, label, h1, h2, h3 {
        font-family: 'Inter', sans-serif;
    }
    
    /* Preserve Streamlit Icon Fonts */
    [data-testid="stSidebarCollapseButton"] *, 
    [data-testid="collapsedControl"] *,
    [data-testid="stIcon"],
    .material-icons,
    [class*="material-symbols"] {
        font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
    }
    
    /* Styled Sidebar Collapse/Expand Button */
    [data-testid="collapsedControl"] button, [data-testid="stSidebarCollapseButton"] button {
        background-color: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(255, 107, 53, 0.3) !important;
        border-radius: 8px !important;
        color: #FF6B35 !important;
        transition: all 0.2s ease !important;
    }
    
    [data-testid="collapsedControl"] button:hover, [data-testid="stSidebarCollapseButton"] button:hover {
        background-color: rgba(255, 107, 53, 0.2) !important;
        border-color: #FF6B35 !important;
    }
    
    .stApp {
        background-color: #0e1117;
        color: #f8f9fa;
    }
    
    /* Header Banner */
    .dashboard-header {
        background: linear-gradient(135deg, rgba(255, 107, 53, 0.15) 0%, rgba(31, 41, 55, 0.4) 100%);
        border: 1px solid rgba(255, 107, 53, 0.3);
        border-radius: 16px;
        padding: 24px 30px;
        margin-bottom: 25px;
        backdrop-filter: blur(10px);
    }
    
    .dashboard-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        letter-spacing: -0.5px;
    }
    
    .dashboard-subtitle {
        font-size: 1.05rem;
        color: #a0aec0;
        margin-top: 6px;
        margin-bottom: 0;
    }
    
    /* Metric Cards */
    div[data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 16px;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: translateY(-3px);
        border-color: #FF6B35;
        box-shadow: 0 6px 15px rgba(255, 107, 53, 0.2);
    }
    
    div[data-testid="metric-container"] label {
        color: #a0aec0 !important;
        font-weight: 500 !important;
        font-size: 0.88rem !important;
    }
    
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1.75rem !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #161b22 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }

    .stTabs [data-baseweb="tab"] {
        height: 48px;
        background-color: rgba(255, 255, 255, 0.03);
        border-radius: 8px 8px 0px 0px;
        padding: 10px 18px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-bottom: none;
        color: #a0aec0;
        font-weight: 500;
        transition: all 0.2s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(180deg, rgba(255, 107, 53, 0.2) 0%, rgba(255, 255, 255, 0.02) 100%);
        border-bottom: 3px solid #FF6B35 !important;
        color: #ffffff !important;
        font-weight: 600;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #FF6B35 0%, #FF8C42 100%);
        color: #ffffff !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    
    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(255, 107, 53, 0.4);
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #0e1117; 
    }
    ::-webkit-scrollbar-thumb {
        background: #FF6B35; 
        border-radius: 4px;
    }
    </style>
    """, unsafe_allow_html=True)

# Custom color palette
COLORS = ['#FF6B35', '#FF8C42', '#FFA94D', '#FFC857', '#FFD97D', '#60D394', '#4ECDC4', '#45B7D1', '#7C83FD', '#B388FF']

@st.cache_data
def load_data():
    file_path = 'data/cleaned_food_delivery_data.csv'
    if not os.path.exists(file_path):
        return None
    try:
        df = pd.read_csv(file_path)
        if 'order_date' in df.columns:
            df['order_date'] = pd.to_datetime(df['order_date'])
        if 'order_month' not in df.columns and 'order_date' in df.columns:
            df['order_month'] = df['order_date'].dt.to_period('M').astype(str)
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def format_currency(value):
    if value >= 10000000:
        return f"₹{value/10000000:.2f}Cr"
    elif value >= 100000:
        return f"₹{value/100000:.2f}L"
    else:
        return f"₹{value:,.2f}"

def main():
    inject_css()
    
    # Header Banner
    st.markdown("""
    <div class="dashboard-header">
        <h1 class="dashboard-title">🍔 Food Delivery Analytics</h1>
        <p class="dashboard-subtitle">Data-Driven Business Intelligence Dashboard</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    if df is None:
        st.error("Data file 'data/cleaned_food_delivery_data.csv' not found. Please ensure the pipeline has executed.")
        return
        
    # --- Sidebar Filters ---
    st.sidebar.header("📊 Filter Data")
    
    min_date = df['order_date'].min().date() if pd.notnull(df['order_date'].min()) else None
    max_date = df['order_date'].max().date() if pd.notnull(df['order_date'].max()) else None
    
    if min_date and max_date:
        date_range = st.sidebar.date_input("Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
    
    cities = df['customer_city'].dropna().unique().tolist()
    selected_cities = st.sidebar.multiselect("City", cities, default=[])
    
    cuisines = df['cuisine_type'].dropna().unique().tolist()
    selected_cuisines = st.sidebar.multiselect("Cuisine Type", cuisines, default=[])
    
    statuses = df['order_status'].dropna().unique().tolist()
    selected_statuses = st.sidebar.multiselect("Order Status", statuses, default=[])
    
    day_types = ["All"] + df['order_day_type'].dropna().unique().tolist() if 'order_day_type' in df.columns else ["All", "Weekday", "Weekend"]
    selected_day_type = st.sidebar.radio("Day Type", day_types)
    
    has_peak_hour = 'is_peak_hour' in df.columns
    if has_peak_hour:
        selected_peak = st.sidebar.radio("Peak Hour", ["All", "Peak Only", "Off-Peak Only"])
    
    st.sidebar.button("Apply Filters", use_container_width=True)
    
    # Apply Filters
    filtered_df = df.copy()
    if 'date_range' in locals() and len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = filtered_df[(filtered_df['order_date'].dt.date >= start_date) & (filtered_df['order_date'].dt.date <= end_date)]
        
    if selected_cities:
        filtered_df = filtered_df[filtered_df['customer_city'].isin(selected_cities)]
    if selected_cuisines:
        filtered_df = filtered_df[filtered_df['cuisine_type'].isin(selected_cuisines)]
    if selected_statuses:
        filtered_df = filtered_df[filtered_df['order_status'].isin(selected_statuses)]
    if selected_day_type != "All" and 'order_day_type' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['order_day_type'] == selected_day_type]
    if has_peak_hour and 'selected_peak' in locals() and selected_peak != "All":
        filtered_df = filtered_df[filtered_df['is_peak_hour'] == (selected_peak == "Peak Only")]
    
    if filtered_df.empty:
        st.warning("No data matches the selected filters.")
        return
        
    # --- KPI Cards ---
    col1, col2, col3, col4, col5, col6, col7 = st.columns(7)
    
    total_orders = len(filtered_df)
    total_revenue = filtered_df['order_value'].sum()
    avg_order_value = filtered_df['order_value'].mean()
    avg_delivery_time = filtered_df['delivery_time_minutes'].mean() if 'delivery_time_minutes' in filtered_df.columns else 0
    cancelled_orders = len(filtered_df[filtered_df['order_status'].str.lower().isin(['cancelled', 'canceled'])]) if 'order_status' in filtered_df.columns else 0
    cancellation_rate = (cancelled_orders / total_orders) * 100 if total_orders > 0 else 0
    avg_rating = filtered_df['delivery_rating'].mean() if 'delivery_rating' in filtered_df.columns else 0
    profit_margin = filtered_df['profit_margin_pct'].mean() if 'profit_margin_pct' in filtered_df.columns else 0
    
    with col1:
        st.metric("📦 Total Orders", f"{total_orders:,}")
    with col2:
        st.metric("💰 Total Revenue", format_currency(total_revenue))
    with col3:
        st.metric("🛒 Avg Order Value", f"₹{avg_order_value:.2f}")
    with col4:
        st.metric("⏱️ Avg Delivery", f"{avg_delivery_time:.0f} min")
    with col5:
        st.metric("❌ Cancel Rate", f"{cancellation_rate:.1f}%")
    with col6:
        st.metric("⭐ Avg Rating", f"{avg_rating:.1f}/5")
    with col7:
        st.metric("📈 Profit Margin", f"{profit_margin:.1f}%")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # --- Tabs ---
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "📊 Executive Overview", 
        "👤 Customer Analytics", 
        "💰 Revenue & Profitability", 
        "🚀 Delivery Performance", 
        "🏪 Restaurant Analytics", 
        "⚙️ Operational Insights",
        "📄 Data Explorer",
        "🔍 SQL Explorer"
    ])
    
    chart_config = {'displayModeBar': False}
    layout_update = dict(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#a0aec0'),
        margin=dict(t=40, b=40, l=40, r=40)
    )
    
    # Tab 1: Executive Overview
    with tab1:
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'order_month' in filtered_df.columns:
                monthly_rev = filtered_df.groupby('order_month')['order_value'].sum().reset_index()
                fig1 = px.line(monthly_rev, x='order_month', y='order_value', title="Monthly Revenue Trend", 
                              template="plotly_dark", color_discrete_sequence=[COLORS[0]], markers=True)
                fig1.update_layout(**layout_update)
                st.plotly_chart(fig1, use_container_width=True, config=chart_config)
            
        with r1c2:
            if 'order_month' in filtered_df.columns:
                monthly_orders = filtered_df.groupby('order_month').size().reset_index(name='orders')
                fig2 = px.bar(monthly_orders, x='order_month', y='orders', title="Monthly Orders Trend",
                              template="plotly_dark", color_discrete_sequence=[COLORS[3]])
                fig2.update_layout(**layout_update)
                st.plotly_chart(fig2, use_container_width=True, config=chart_config)
                
        r2c1, r2c2 = st.columns(2)
        with r2c1:
            if 'order_status' in filtered_df.columns:
                status_dist = filtered_df['order_status'].value_counts().reset_index()
                status_dist.columns = ['Status', 'Count']
                fig3 = px.pie(status_dist, names='Status', values='Count', hole=0.6, title="Order Status Distribution",
                              template="plotly_dark", color_discrete_sequence=COLORS)
                fig3.update_layout(**layout_update)
                st.plotly_chart(fig3, use_container_width=True, config=chart_config)
                
        with r2c2:
            if 'payment_mode' in filtered_df.columns:
                payment_dist = filtered_df['payment_mode'].value_counts().reset_index()
                payment_dist.columns = ['Payment Mode', 'Count']
                fig4 = px.pie(payment_dist, names='Payment Mode', values='Count', hole=0.6, title="Payment Mode Distribution",
                              template="plotly_dark", color_discrete_sequence=COLORS[::-1])
                fig4.update_layout(**layout_update)
                st.plotly_chart(fig4, use_container_width=True, config=chart_config)
                
        r3c1, r3c2 = st.columns(2)
        with r3c1:
            if 'customer_city' in filtered_df.columns:
                top_cities = filtered_df.groupby('customer_city')['order_value'].sum().nlargest(10).reset_index()
                fig5 = px.bar(top_cities, y='customer_city', x='order_value', orientation='h', title="Top 10 Cities by Revenue",
                              template="plotly_dark", color='order_value', color_continuous_scale=['#FF6B35', '#FFC857'])
                fig5.update_layout(**layout_update)
                fig5.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig5, use_container_width=True, config=chart_config)
                
        with r3c2:
            if 'cuisine_type' in filtered_df.columns:
                top_cuisines = filtered_df.groupby('cuisine_type')['order_value'].sum().nlargest(10).reset_index()
                fig6 = px.bar(top_cuisines, y='cuisine_type', x='order_value', orientation='h', title="Top 10 Cuisines by Revenue",
                              template="plotly_dark", color='order_value', color_continuous_scale=['#FF6B35', '#60D394'])
                fig6.update_layout(**layout_update)
                fig6.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig6, use_container_width=True, config=chart_config)

    # Tab 2: Customer Analytics
    with tab2:
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'customer_age_group' in filtered_df.columns:
                age_dist = filtered_df['customer_age_group'].value_counts().reset_index()
                age_dist.columns = ['Age Group', 'Count']
                fig7 = px.bar(age_dist, x='Age Group', y='Count', title="Age Group Distribution",
                              template="plotly_dark", color_discrete_sequence=[COLORS[1]])
                fig7.update_layout(**layout_update)
                st.plotly_chart(fig7, use_container_width=True, config=chart_config)
                
        with r1c2:
            if 'customer_age_group' in filtered_df.columns:
                age_aov = filtered_df.groupby('customer_age_group')['order_value'].mean().reset_index()
                fig8 = px.bar(age_aov, x='customer_age_group', y='order_value', title="Age Group vs Avg Order Value",
                              template="plotly_dark", color_discrete_sequence=[COLORS[4]])
                fig8.update_layout(**layout_update)
                st.plotly_chart(fig8, use_container_width=True, config=chart_config)
                
        r2c1, r2c2 = st.columns(2)
        with r2c1:
            fig11 = px.histogram(filtered_df, x='order_value', nbins=50, title="Order Value Distribution",
                                 template="plotly_dark", color_discrete_sequence=[COLORS[5]])
            fig11.update_layout(**layout_update)
            st.plotly_chart(fig11, use_container_width=True, config=chart_config)
            
        with r2c2:
            if 'customer_name' in filtered_df.columns:
                top_cust = filtered_df.groupby('customer_name')['order_value'].sum().nlargest(10).reset_index()
                fig12 = px.bar(top_cust, x='customer_name', y='order_value', title="Top 10 Customers by Total Spend",
                               template="plotly_dark", color='order_value', color_continuous_scale=['#FFC857', '#FF6B35'])
                fig12.update_layout(**layout_update)
                st.plotly_chart(fig12, use_container_width=True, config=chart_config)

    # Tab 3: Revenue & Profitability
    with tab3:
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'order_month' in filtered_df.columns and 'profit_margin' in filtered_df.columns:
                rev_prof = filtered_df.groupby('order_month')[['order_value', 'profit_margin']].sum().reset_index()
                fig13 = go.Figure()
                fig13.add_trace(go.Scatter(x=rev_prof['order_month'], y=rev_prof['order_value'], name='Revenue', 
                                           line=dict(color=COLORS[0], width=3)))
                fig13.add_trace(go.Scatter(x=rev_prof['order_month'], y=rev_prof['profit_margin'], name='Profit', 
                                           yaxis='y2', line=dict(color=COLORS[5], width=3)))
                fig13.update_layout(title="Monthly Revenue vs Profit", template="plotly_dark", 
                                    yaxis=dict(title='Revenue'), 
                                    yaxis2=dict(title='Profit', overlaying='y', side='right'),
                                    **layout_update)
                st.plotly_chart(fig13, use_container_width=True, config=chart_config)
                
        with r1c2:
            if 'cuisine_type' in filtered_df.columns:
                cuisine_rev = filtered_df.groupby('cuisine_type')['order_value'].sum().reset_index()
                fig14 = px.treemap(cuisine_rev, path=['cuisine_type'], values='order_value', title="Revenue by Cuisine",
                                   color='order_value', color_continuous_scale=['#FF6B35', '#FFC857', '#60D394'])
                fig14.update_layout(**layout_update)
                st.plotly_chart(fig14, use_container_width=True, config=chart_config)
                
        r2c1, r2c2 = st.columns(2)
        with r2c1:
            if 'discount_percentage' in filtered_df.columns and 'profit_margin_pct' in filtered_df.columns:
                fig15 = px.scatter(filtered_df.sample(min(5000, len(filtered_df))), x='discount_percentage', y='profit_margin_pct', 
                                   title="Discount Impact on Profit Margin", template="plotly_dark",
                                   color_discrete_sequence=[COLORS[2]], opacity=0.5)
                fig15.update_layout(**layout_update)
                st.plotly_chart(fig15, use_container_width=True, config=chart_config)
                
        with r2c2:
            if 'payment_mode' in filtered_df.columns:
                pay_rev = filtered_df.groupby('payment_mode')['order_value'].sum().reset_index()
                fig18 = px.bar(pay_rev, x='payment_mode', y='order_value', title="Revenue by Payment Mode",
                               template="plotly_dark", color='order_value', color_continuous_scale=['#4ECDC4', '#7C83FD'])
                fig18.update_layout(**layout_update)
                st.plotly_chart(fig18, use_container_width=True, config=chart_config)

    # Tab 4: Delivery Performance
    with tab4:
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'delivery_time_minutes' in filtered_df.columns:
                fig19 = px.histogram(filtered_df, x='delivery_time_minutes', nbins=40, title="Delivery Time Distribution",
                                     template="plotly_dark", color_discrete_sequence=[COLORS[7]])
                fig19.update_layout(**layout_update)
                st.plotly_chart(fig19, use_container_width=True, config=chart_config)
                
        with r1c2:
            if 'customer_city' in filtered_df.columns and 'delivery_time_minutes' in filtered_df.columns:
                city_del = filtered_df.groupby('customer_city')['delivery_time_minutes'].mean().nlargest(15).reset_index()
                fig20 = px.bar(city_del, y='customer_city', x='delivery_time_minutes', orientation='h', 
                               title="Avg Delivery Time by City", template="plotly_dark",
                               color='delivery_time_minutes', color_continuous_scale=['#60D394', '#FF6B35'])
                fig20.update_layout(**layout_update)
                fig20.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig20, use_container_width=True, config=chart_config)
                
        r2c1, r2c2 = st.columns(2)
        with r2c1:
            if 'delivery_distance_km' in filtered_df.columns and 'delivery_time_minutes' in filtered_df.columns:
                fig21 = px.scatter(filtered_df.sample(min(5000, len(filtered_df))), x='delivery_distance_km', y='delivery_time_minutes', 
                                   title="Distance vs Delivery Time", template="plotly_dark",
                                   color_discrete_sequence=[COLORS[8]], opacity=0.5)
                fig21.update_layout(**layout_update)
                st.plotly_chart(fig21, use_container_width=True, config=chart_config)
                
        with r2c2:
            if 'delivery_performance' in filtered_df.columns:
                perf_dist = filtered_df['delivery_performance'].value_counts().reset_index()
                perf_dist.columns = ['Performance', 'Count']
                fig22 = px.pie(perf_dist, names='Performance', values='Count', hole=0.6, title="Delivery Performance Breakdown",
                               template="plotly_dark", color_discrete_sequence=[COLORS[5], COLORS[0], COLORS[3]])
                fig22.update_layout(**layout_update)
                st.plotly_chart(fig22, use_container_width=True, config=chart_config)

    # Tab 5: Restaurant Analytics
    with tab5:
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'restaurant_name' in filtered_df.columns and 'restaurant_rating' in filtered_df.columns:
                rest_counts = filtered_df['restaurant_name'].value_counts()
                valid_rests = rest_counts[rest_counts >= 50].index
                top_rated = filtered_df[filtered_df['restaurant_name'].isin(valid_rests)].groupby('restaurant_name')['restaurant_rating'].mean().nlargest(15).reset_index()
                fig25 = px.bar(top_rated, y='restaurant_name', x='restaurant_rating', orientation='h', 
                               title="Top 15 Restaurants by Rating (>50 orders)", template="plotly_dark",
                               color='restaurant_rating', color_continuous_scale=['#FFC857', '#60D394'])
                fig25.update_layout(**layout_update)
                fig25.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig25, use_container_width=True, config=chart_config)
                
        with r1c2:
            if 'restaurant_name' in filtered_df.columns:
                top_orders = filtered_df['restaurant_name'].value_counts().nlargest(15).reset_index()
                top_orders.columns = ['Restaurant', 'Orders']
                fig26 = px.bar(top_orders, y='Restaurant', x='Orders', orientation='h', 
                               title="Top 15 Restaurants by Orders", template="plotly_dark",
                               color='Orders', color_continuous_scale=['#7C83FD', '#FF6B35'])
                fig26.update_layout(**layout_update)
                fig26.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig26, use_container_width=True, config=chart_config)

    # Tab 6: Operational Insights
    with tab6:
        st.markdown("### ⚙️ Operational Efficiency & Demand Analysis")
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            if 'order_hour' in filtered_df.columns:
                hourly_counts = filtered_df.groupby('order_hour').size().reset_index(name='Orders')
                fig31 = px.bar(hourly_counts, x='order_hour', y='Orders', title="Peak Demand by Hour of Day",
                               template="plotly_dark", color_discrete_sequence=[COLORS[0]])
                fig31.update_layout(**layout_update)
                st.plotly_chart(fig31, use_container_width=True, config=chart_config)

        with r1c2:
            if 'cancellation_reason' in filtered_df.columns:
                canc_counts = filtered_df['cancellation_reason'].dropna().value_counts().reset_index()
                canc_counts.columns = ['Reason', 'Count']
                fig32 = px.bar(canc_counts, y='Reason', x='Count', orientation='h', title="Order Cancellation Reasons",
                               template="plotly_dark", color='Count', color_continuous_scale=['#FFC857', '#FF6B35'])
                fig32.update_layout(**layout_update)
                fig32.update_yaxes(categoryorder='total ascending')
                st.plotly_chart(fig32, use_container_width=True, config=chart_config)

    # Tab 7: Data Explorer
    with tab7:
        st.markdown("### 📄 Analytical Dataset Explorer")
        st.markdown(f"Total Rows: **{len(filtered_df):,}** | Columns: **{len(filtered_df.columns)}**")
        st.dataframe(filtered_df, use_container_width=True)

        csv_data = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data CSV",
            data=csv_data,
            file_name="filtered_food_delivery_data.csv",
            mime="text/csv",
        )

    # Tab 8: SQL Explorer
    with tab8:
        st.markdown("### 🔍 SQL Database Explorer")
        st.markdown("Query the `food_delivery.db` database directly.")
        
        db_path = 'data/food_delivery.db'
        if not os.path.exists(db_path):
            db_conn = sqlite3.connect(':memory:')
            df.to_sql('food_delivery_orders', db_conn, index=False)
        else:
            db_conn = sqlite3.connect(db_path)
            
        query_options = {
            "Custom Query": "",
            "1. Total revenue by city": "SELECT customer_city, SUM(order_value) as total_revenue FROM food_delivery_orders GROUP BY customer_city ORDER BY total_revenue DESC LIMIT 10;",
            "2. Top 5 cuisines by order volume": "SELECT cuisine_type, COUNT(order_id) as total_orders FROM food_delivery_orders GROUP BY cuisine_type ORDER BY total_orders DESC LIMIT 5;",
            "3. Average delivery time by peak/off-peak": "SELECT is_peak_hour, AVG(delivery_time_minutes) as avg_time FROM food_delivery_orders GROUP BY is_peak_hour;",
            "4. Restaurants with worst cancellation rates": "SELECT restaurant_name, COUNT(CASE WHEN order_status IN ('Cancelled', 'Canceled') THEN 1 END) * 100.0 / COUNT(order_id) as cancel_rate_pct FROM food_delivery_orders GROUP BY restaurant_name HAVING COUNT(order_id) > 50 ORDER BY cancel_rate_pct DESC LIMIT 10;"
        }
        
        selected_query = st.selectbox("Select a predefined query or write your own:", list(query_options.keys()))
        sql_query = st.text_area("SQL Query", value=query_options[selected_query], height=140)
        
        if st.button("▶️ Execute Query"):
            if sql_query.strip():
                try:
                    result_df = pd.read_sql_query(sql_query, db_conn)
                    st.success(f"Query executed successfully! {len(result_df)} rows returned.")
                    st.dataframe(result_df, use_container_width=True)
                except Exception as e:
                    st.error(f"Error executing query: {e}")

if __name__ == "__main__":
    main()

# WSGI/ASGI entry point
def handler(request=None, response=None):
    return "Streamlit Dashboard active."

app = handler
