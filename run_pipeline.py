import os
import sys
import time

# Enforce UTF-8 output encoding for Windows compatibility
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Import pipeline components
from src import data_loader
from src import data_cleaning
from src import feature_engineering
from src import database_setup
from src import eda_analysis

def main():
    start_time = time.time()
    print("==========================================================")
    print("ONLINE FOOD DELIVERY ANALYSIS - DATA PIPELINE RUNNER")
    print("==========================================================")

    project_root = os.path.dirname(os.path.abspath(__file__))
    raw_data_path = os.path.join(project_root, 'data', 'raw_food_delivery_data.csv')
    cleaned_data_path = os.path.join(project_root, 'data', 'cleaned_food_delivery_data.csv')
    file_id = '1ln_YbLXHZjah8c-zgrT_zacnfSwTB9ZE'

    # Step 1: Download / Load Raw Data
    print("\n--- STEP 1: Data Collection & Loading ---")
    if not os.path.exists(raw_data_path):
        try:
            data_loader.download_data(file_id, raw_data_path)
        except Exception as e:
            print(f"Failed to download raw data: {e}")
            print("Please ensure internet connection or download manually to data/raw_food_delivery_data.csv")
    else:
        print(f"Raw data already exists at {raw_data_path}")

    raw_df = data_loader.load_data(raw_data_path)
    if raw_df.empty:
        print("Error: Empty dataset loaded. Exiting pipeline.")
        return

    # Step 2: Data Cleaning & Preprocessing
    print("\n--- STEP 2: Data Cleaning & Preprocessing ---")
    cleaned_df = data_cleaning.clean_data(raw_df)

    # Step 3: Feature Engineering
    print("\n--- STEP 3: Feature Engineering ---")
    enhanced_df = feature_engineering.create_features(cleaned_df)
    
    # Save processed dataframe
    os.makedirs(os.path.dirname(cleaned_data_path), exist_ok=True)
    enhanced_df.to_csv(cleaned_data_path, index=False)
    print(f"Processed dataset saved to {cleaned_data_path} ({enhanced_df.shape[0]} rows, {enhanced_df.shape[1]} cols)")

    # Step 4: SQL Database Setup
    print("\n--- STEP 4: SQL Database Setup ---")
    database_setup.main()

    # Step 5: Exploratory Data Analysis (EDA)
    print("\n--- STEP 5: Exploratory Data Analysis (EDA) ---")
    eda_analysis.run_eda()

    elapsed = time.time() - start_time
    print("\n==========================================================")
    print(f"PIPELINE EXECUTED SUCCESSFULLY IN {elapsed:.2f} SECONDS!")
    print("==========================================================")
    print("\nDeliverables generated:")
    print("1. Cleaned & Engineered Dataset: data/cleaned_food_delivery_data.csv")
    print("2. SQLite Database: data/food_delivery.db")
    print("3. Visual EDA Charts: output/charts/ (16 charts)")
    print("\nTo launch interactive dashboard: streamlit run app.py")


if __name__ == '__main__':
    main()
