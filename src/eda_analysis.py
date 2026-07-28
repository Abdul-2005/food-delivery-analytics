import os
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set aesthetic visual style for charts
plt.style.use('dark_background')

BG_COLOR = '#0e1117'
CARD_BG = '#1a1f2c'
TEXT_COLOR = '#f8f9fa'
ACCENT_COLOR = '#FF6B35'
SECONDARY_ACCENT = '#FFC857'

def set_chart_style(fig, ax, title, xlabel="", ylabel=""):
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(CARD_BG)
    ax.set_title(title, color=TEXT_COLOR, fontsize=14, pad=15, fontweight='bold')
    if xlabel:
        ax.set_xlabel(xlabel, color=TEXT_COLOR, fontsize=11, labelpad=10)
    if ylabel:
        ax.set_ylabel(ylabel, color=TEXT_COLOR, fontsize=11, labelpad=10)
    ax.tick_params(colors=TEXT_COLOR, labelsize=10)
    for spine in ax.spines.values():
        spine.set_color('#333846')
    ax.grid(True, linestyle='--', alpha=0.3, color='#44495a')

def run_eda(output_dir: str = 'output/charts') -> None:
    """Performs comprehensive EDA and saves 16 publication quality charts."""
    print("Starting Exploratory Data Analysis (EDA)...")
    
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(project_root, 'data', 'cleaned_food_delivery_data.csv')
    charts_dir = os.path.join(project_root, output_dir)
    os.makedirs(charts_dir, exist_ok=True)

    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Please clean and engineer data first.")
        return

    df = pd.read_csv(data_path)
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date'])

    print(f"Loaded {len(df)} records for EDA.")

    # 1. Order Value Distribution
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.histplot(df['order_value'], kde=True, color=ACCENT_COLOR, bins=40, ax=ax)
    set_chart_style(fig, ax, "Distribution of Order Values (INR)", "Order Value (₹)", "Frequency")
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, '1_order_value_distribution.png'), dpi=300)
    plt.close()

    # 2. Delivery Time Distribution
    if 'delivery_time_minutes' in df.columns:
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(df['delivery_time_minutes'].dropna(), kde=True, color='#4ECDC4', bins=40, ax=ax)
        set_chart_style(fig, ax, "Distribution of Delivery Time (Minutes)", "Delivery Time (min)", "Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '2_delivery_time_distribution.png'), dpi=300)
        plt.close()

    # 3. Top 10 Cities by Revenue
    if 'customer_city' in df.columns:
        top_cities = df.groupby('customer_city')['order_value'].sum().nlargest(10).reset_index()
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = sns.color_palette("Oranges_r", len(top_cities))
        sns.barplot(data=top_cities, y='customer_city', x='order_value', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Top 10 Cities by Total Revenue", "Revenue (₹)", "City")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '3_top_cities_revenue.png'), dpi=300)
        plt.close()

    # 4. Top 10 Cuisines by Order Volume
    if 'cuisine_type' in df.columns:
        top_cuisines = df['cuisine_type'].value_counts().nlargest(10).reset_index()
        top_cuisines.columns = ['cuisine_type', 'count']
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = sns.color_palette("viridis", len(top_cuisines))
        sns.barplot(data=top_cuisines, x='count', y='cuisine_type', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Top 10 Cuisines by Order Volume", "Number of Orders", "Cuisine")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '4_top_cuisines_volume.png'), dpi=300)
        plt.close()

    # 5. Weekend vs Weekday Demand
    if 'order_day_type' in df.columns:
        day_comp = df.groupby('order_day_type').agg({'order_id': 'count', 'order_value': 'mean'}).reset_index()
        fig, ax1 = plt.subplots(figsize=(8, 5))
        sns.barplot(data=day_comp, x='order_day_type', y='order_id', palette=['#FF6B35', '#45B7D1'], ax=ax1)
        set_chart_style(fig, ax1, "Weekend vs Weekday Demand Comparison", "Day Type", "Total Orders")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '5_weekend_vs_weekday.png'), dpi=300)
        plt.close()

    # 6. Distance vs Delivery Delay
    if 'delivery_distance_km' in df.columns and 'delivery_delay_minutes' in df.columns:
        sample_df = df.sample(min(2000, len(df)))
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.regplot(data=sample_df, x='delivery_distance_km', y='delivery_delay_minutes', 
                    scatter_kws={'alpha':0.3, 'color':'#FFC857'}, line_kws={'color':'#FF6B35'}, ax=ax)
        set_chart_style(fig, ax, "Delivery Distance vs. Delivery Delay", "Distance (km)", "Delay (minutes)")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '6_distance_vs_delay.png'), dpi=300)
        plt.close()

    # 7. Cancellation Reasons Breakdown
    if 'cancellation_reason' in df.columns:
        canc_df = df['cancellation_reason'].dropna().value_counts().reset_index()
        canc_df.columns = ['reason', 'count']
        if not canc_df.empty:
            fig, ax = plt.subplots(figsize=(10, 5))
            colors = sns.color_palette("Reds_r", len(canc_df))
            sns.barplot(data=canc_df, y='reason', x='count', palette=colors, ax=ax)
            set_chart_style(fig, ax, "Order Cancellation Reasons Breakdown", "Count", "Reason")
            plt.tight_layout()
            plt.savefig(os.path.join(charts_dir, '7_cancellation_reasons.png'), dpi=300)
            plt.close()

    # 8. Correlation Heatmap
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 1:
        fig, ax = plt.subplots(figsize=(12, 8))
        corr = df[numeric_cols].corr()
        sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax, cbar=True,
                    annot_kws={'size': 8}, linewidths=0.5)
        set_chart_style(fig, ax, "Correlation Heatmap of Numeric Features")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '8_correlation_heatmap.png'), dpi=300)
        plt.close()

    # 9. Customer Age Group vs Avg Order Value
    if 'customer_age_group' in df.columns:
        age_aov = df.groupby('customer_age_group')['order_value'].mean().reset_index()
        fig, ax = plt.subplots(figsize=(9, 5))
        colors = sns.color_palette("Blues_r", len(age_aov))
        sns.barplot(data=age_aov, x='customer_age_group', y='order_value', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Average Order Value by Customer Age Group", "Age Group", "Avg Order Value (₹)")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '9_age_group_vs_aov.png'), dpi=300)
        plt.close()

    # 10. Monthly Revenue Trend
    if 'order_month' in df.columns:
        monthly_rev = df.groupby('order_month')['order_value'].sum().reset_index()
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.lineplot(data=monthly_rev, x='order_month', y='order_value', marker='o', color=ACCENT_COLOR, linewidth=2.5, ax=ax)
        set_chart_style(fig, ax, "Monthly Revenue Trend", "Month", "Total Revenue (₹)")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '10_monthly_revenue_trend.png'), dpi=300)
        plt.close()

    # 11. Discount vs Profit Margin Percentage
    if 'discount_percentage' in df.columns and 'profit_margin_pct' in df.columns:
        sample_df = df.sample(min(2000, len(df)))
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.scatterplot(data=sample_df, x='discount_percentage', y='profit_margin_pct', alpha=0.5, color='#60D394', ax=ax)
        set_chart_style(fig, ax, "Impact of Discount % on Profit Margin %", "Discount (%)", "Profit Margin (%)")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '11_discount_vs_profit_margin.png'), dpi=300)
        plt.close()

    # 12. City-wise Average Delivery Time
    if 'customer_city' in df.columns and 'delivery_time_minutes' in df.columns:
        city_time = df.groupby('customer_city')['delivery_time_minutes'].mean().nlargest(10).reset_index()
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = sns.color_palette("YlOrRd_r", len(city_time))
        sns.barplot(data=city_time, y='customer_city', x='delivery_time_minutes', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Average Delivery Time by City (Top 10 Slowest)", "Avg Delivery Time (min)", "City")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '12_avg_delivery_time_by_city.png'), dpi=300)
        plt.close()

    # 13. Rating vs Delivery Time Brackets
    if 'delivery_rating' in df.columns and 'delivery_time_minutes' in df.columns:
        df['time_bracket'] = pd.cut(df['delivery_time_minutes'], bins=[0, 20, 30, 45, 60, 120],
                                    labels=['<20 min', '20-30 min', '30-45 min', '45-60 min', '>60 min'])
        bracket_rating = df.groupby('time_bracket', observed=False)['delivery_rating'].mean().reset_index()
        fig, ax = plt.subplots(figsize=(9, 5))
        colors = sns.color_palette("Greens_r", len(bracket_rating))
        sns.barplot(data=bracket_rating, x='time_bracket', y='delivery_rating', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Average Delivery Rating by Delivery Duration", "Delivery Duration", "Avg Delivery Rating (1-5)")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '13_rating_vs_delivery_time.png'), dpi=300)
        plt.close()

    # 14. Top 15 Restaurants by Rating (>50 orders)
    if 'restaurant_name' in df.columns and 'restaurant_rating' in df.columns:
        rest_counts = df['restaurant_name'].value_counts()
        valid_rests = rest_counts[rest_counts >= 50].index
        top_rests = df[df['restaurant_name'].isin(valid_rests)].groupby('restaurant_name')['restaurant_rating'].mean().nlargest(15).reset_index()
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = sns.color_palette("Spectral", len(top_rests))
        sns.barplot(data=top_rests, y='restaurant_name', x='restaurant_rating', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Top 15 Restaurants by Rating (Min 50 Orders)", "Avg Rating", "Restaurant")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '14_top_restaurants_rating.png'), dpi=300)
        plt.close()

    # 15. Hourly Peak Demand Analysis
    if 'order_hour' in df.columns:
        hourly_demand = df.groupby('order_hour').size().reset_index(name='order_count')
        fig, ax = plt.subplots(figsize=(11, 5))
        colors = sns.color_palette("Purples_r", len(hourly_demand))
        sns.barplot(data=hourly_demand, x='order_hour', y='order_count', palette=colors, ax=ax)
        set_chart_style(fig, ax, "Hourly Order Demand Distribution", "Hour of Day (0-23)", "Total Orders")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '15_hourly_peak_demand.png'), dpi=300)
        plt.close()

    # 16. Payment Mode Distribution
    if 'payment_mode' in df.columns:
        pay_dist = df['payment_mode'].value_counts()
        fig, ax = plt.subplots(figsize=(7, 7))
        colors = ['#FF6B35', '#FFC857', '#4ECDC4', '#45B7D1', '#7C83FD']
        ax.pie(pay_dist, labels=pay_dist.index, autopct='%1.1f%%', startangle=140, colors=colors[:len(pay_dist)],
               textprops={'color': TEXT_COLOR, 'fontsize': 11})
        fig.patch.set_facecolor(BG_COLOR)
        ax.set_title("Payment Mode Preferences Breakdown", color=TEXT_COLOR, fontsize=14, pad=15, fontweight='bold')
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, '16_payment_mode_distribution.png'), dpi=300)
        plt.close()

    print(f"EDA successfully completed! All 16 charts saved to {charts_dir}")

def main():
    run_eda()

if __name__ == '__main__':
    main()
