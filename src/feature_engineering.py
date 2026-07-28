import os
import sys
import pandas as pd
import numpy as np

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Creates derived features from the cleaned DataFrame."""
    print("Starting feature engineering process...")
    initial_cols = len(df.columns)
    
    # Ensure order_date is datetime
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
        
        # 1. order_day_type
        df['order_day_type'] = np.where(df['order_date'].dt.dayofweek >= 5, 'Weekend', 'Weekday')
        
        # 2. order_month
        df['order_month'] = df['order_date'].dt.month
        
        # 3. order_day_of_week
        df['order_day_of_week'] = df['order_date'].dt.day_name()
    
    # 4 & 5. order_hour and is_peak_hour
    if 'order_time' in df.columns:
        # Assuming order_time is a string like HH:MM or similar, or datetime
        try:
            df['order_hour'] = pd.to_datetime(df['order_time'], format='%H:%M:%S', errors='coerce').dt.hour
            # fallback if it was already datetime or different format
            df['order_hour'] = df['order_hour'].fillna(pd.to_datetime(df['order_time'], errors='coerce').dt.hour)
        except:
            pass
    elif 'order_date' in df.columns:
        df['order_hour'] = df['order_date'].dt.hour

    if 'order_hour' in df.columns:
        peak_hours = [12, 13, 14, 19, 20, 21, 22]
        df['is_peak_hour'] = df['order_hour'].isin(peak_hours)

    # 6. profit_margin_pct
    if 'profit_margin' in df.columns and 'order_value' in df.columns:
        df['profit_margin_pct'] = np.where(df['order_value'] > 0, 
                                           (df['profit_margin'] / df['order_value']) * 100, 
                                           0)

    # 7. delivery_performance
    if 'delivery_delay_minutes' in df.columns:
        conditions = [
            (df['delivery_delay_minutes'] <= 0),
            (df['delivery_delay_minutes'] > 0) & (df['delivery_delay_minutes'] <= 10),
            (df['delivery_delay_minutes'] > 10)
        ]
        choices = ['On-Time', 'Minor Delay', 'Major Delay']
        df['delivery_performance'] = np.select(conditions, choices, default='Unknown')

    # 8. customer_age_group
    if 'customer_age' in df.columns:
        conditions = [
            (df['customer_age'] < 25),
            (df['customer_age'] >= 25) & (df['customer_age'] <= 35),
            (df['customer_age'] > 35) & (df['customer_age'] <= 50),
            (df['customer_age'] > 50)
        ]
        choices = ['Youth (<25)', 'Young Adult (25-35)', 'Middle Aged (36-50)', 'Senior (50+)']
        df['customer_age_group'] = np.select(conditions, choices, default='Unknown')

    # 9. delivery_speed_kmh
    if 'delivery_distance_km' in df.columns and 'delivery_time_minutes' in df.columns:
        df['delivery_speed_kmh'] = np.where(
            df['delivery_time_minutes'] > 0,
            df['delivery_distance_km'] / (df['delivery_time_minutes'] / 60),
            0
        )

    # 10. order_value_category
    if 'order_value' in df.columns:
        conditions = [
            (df['order_value'] < 200),
            (df['order_value'] >= 200) & (df['order_value'] < 500),
            (df['order_value'] >= 500) & (df['order_value'] < 1000),
            (df['order_value'] >= 1000)
        ]
        choices = ['Low (<200)', 'Medium (200-500)', 'High (500-1000)', 'Premium (1000+)']
        df['order_value_category'] = np.select(conditions, choices, default='Unknown')

    final_cols = len(df.columns)
    print(f"\n--- Feature Engineering Summary ---")
    print(f"Features created: {final_cols - initial_cols}")
    print(f"New columns: {list(set(df.columns) - set(df.columns[:initial_cols]))}")

    return df

def main():
    """Main function to run the feature engineering pipeline."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(project_root, 'data', 'cleaned_food_delivery_data.csv')

    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: {data_path} not found. Please run data_cleaning.py first.")
        return

    enhanced_df = create_features(df)

    # Save enhanced data (overwrite)
    enhanced_df.to_csv(data_path, index=False)
    print(f"\nEnhanced data saved to {data_path}")

if __name__ == '__main__':
    main()
