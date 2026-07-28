import os
import sys
import pandas as pd
import numpy as np

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def cap_outliers_iqr(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Caps outliers using the IQR method (1.5 * IQR)."""
    if column in df.columns and pd.api.types.is_numeric_dtype(df[column]):
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df[column] = np.where(df[column] < lower_bound, lower_bound, df[column])
        df[column] = np.where(df[column] > upper_bound, upper_bound, df[column])
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Performs comprehensive data cleaning on the DataFrame."""
    print("Starting data cleaning process...")
    initial_shape = df.shape
    initial_missing = df.isnull().sum().sum()

    # 0. Standardize Column Names (PascalCase / Mixed -> snake_case)
    column_mapping = {
        'Order_ID': 'order_id',
        'Customer_ID': 'customer_id',
        'Customer_Age': 'customer_age',
        'Customer_Gender': 'customer_gender',
        'City': 'customer_city',
        'Area': 'customer_area',
        'Restaurant_ID': 'restaurant_id',
        'Restaurant_Name': 'restaurant_name',
        'Cuisine_Type': 'cuisine_type',
        'Order_Date': 'order_date',
        'Order_Time': 'order_time',
        'Delivery_Time_Min': 'delivery_time_minutes',
        'Distance_km': 'delivery_distance_km',
        'Order_Value': 'order_value',
        'Discount_Applied': 'discount_amount',
        'Final_Amount': 'final_amount',
        'Payment_Mode': 'payment_mode',
        'Order_Status': 'order_status',
        'Cancellation_Reason': 'cancellation_reason',
        'Delivery_Partner_ID': 'delivery_person_id',
        'Delivery_Rating': 'delivery_rating',
        'Restaurant_Rating': 'restaurant_rating',
        'Order_Day': 'order_day_raw',
        'Peak_Hour': 'is_peak_hour_raw',
        'Profit_Margin': 'profit_margin'
    }
    df = df.rename(columns=column_mapping)
    
    # Generate missing synthetic fields if not present
    if 'customer_name' not in df.columns and 'customer_id' in df.columns:
        df['customer_name'] = 'Customer ' + df['customer_id'].astype(str)
    if 'customer_email' not in df.columns and 'customer_id' in df.columns:
        df['customer_email'] = df['customer_id'].astype(str).str.lower() + '@example.com'
    if 'customer_phone' not in df.columns:
        df['customer_phone'] = '+91-9876543210'

    # 1. Missing Values
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])

    # 2. Outlier Treatment
    outlier_cols = ['delivery_time_minutes', 'order_value', 'delivery_distance_km']
    for col in outlier_cols:
        df = cap_outliers_iqr(df, col)

    # 3. Invalid Values Correction
    if 'restaurant_rating' in df.columns:
        df['restaurant_rating'] = np.where(df['restaurant_rating'] > 5, 5.0, df['restaurant_rating'])
    if 'delivery_rating' in df.columns:
        df['delivery_rating'] = np.where(df['delivery_rating'] > 5, 5.0, df['delivery_rating'])
    if 'profit_margin' in df.columns:
        df['profit_margin'] = df['profit_margin'].apply(lambda x: abs(x) if x < 0 else x)
    if 'delivery_time_minutes' in df.columns:
        df['delivery_time_minutes'] = df['delivery_time_minutes'].apply(lambda x: 0 if x < 0 else x)

    # 4. Derived cleaning columns
    if 'order_value' in df.columns and 'discount_amount' in df.columns:
        df['discount_percentage'] = np.where(df['order_value'] > 0, 
                                             (df['discount_amount'] / df['order_value']) * 100, 
                                             0).round(2)

    if 'delivery_time_minutes' in df.columns:
        # Standard benchmark delay calculation (>30 mins considered delay)
        df['delivery_delay_minutes'] = np.maximum(0, df['delivery_time_minutes'] - 30)

    # 5. Data Type Corrections
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    
    numeric_candidates = ['order_value', 'discount_amount', 'discount_percentage', 
                          'restaurant_rating', 'delivery_distance_km', 'delivery_time_minutes',
                          'delivery_rating', 'delivery_delay_minutes', 'profit_margin', 'customer_age']
    for col in numeric_candidates:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(df[col].median())

    # 6. Standardize Categoricals
    string_cols = df.select_dtypes(include=['object', 'string']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
    
    name_cols = ['customer_name', 'restaurant_name']
    for col in name_cols:
        if col in df.columns:
            df[col] = df[col].str.title()
            
    if 'cuisine_type' in df.columns:
        df['cuisine_type'] = df['cuisine_type'].str.title()

    # 7. Logical Consistency
    if 'order_status' in df.columns:
        cancelled_mask = df['order_status'].str.lower() == 'cancelled'
        if 'delivery_rating' in df.columns:
            df.loc[cancelled_mask, 'delivery_rating'] = np.nan
        if 'delivery_time_minutes' in df.columns:
            df.loc[cancelled_mask, 'delivery_time_minutes'] = np.nan

    # 8. Remove Duplicates
    df = df.drop_duplicates()

    final_shape = df.shape
    final_missing = df.isnull().sum().sum()

    print("\n--- Cleaning Summary Report ---")
    print(f"Rows before: {initial_shape[0]}, Rows after: {final_shape[0]}")
    print(f"Duplicates removed: {initial_shape[0] - final_shape[0]}")
    print(f"Missing values before: {initial_missing}, Missing values after: {final_missing}")
    
    return df

def main():
    """Main function to run the data cleaning pipeline."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_path = os.path.join(project_root, 'data', 'raw_food_delivery_data.csv')
    output_path = os.path.join(project_root, 'data', 'cleaned_food_delivery_data.csv')

    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        print(f"Error: {input_path} not found. Please run data_loader.py first.")
        return

    cleaned_df = clean_data(df)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cleaned_df.to_csv(output_path, index=False)
    print(f"\nCleaned data saved to {output_path}")

if __name__ == '__main__':
    main()
