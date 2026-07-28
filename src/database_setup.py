import pandas as pd
from sqlalchemy import create_engine, text
import os
import sqlite3

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "data", "cleaned_food_delivery_data.csv")
    db_path = os.path.join(base_dir, "data", "food_delivery.db")
    
    if not os.path.exists(csv_path):
        print(f"Error: CSV file not found at {csv_path}")
        return
        
    print(f"Reading cleaned data from {csv_path}...")
    df = pd.read_csv(csv_path)
    print(f"Successfully read {len(df)} rows and {len(df.columns)} columns.")
    
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Removed existing database file.")
    
    print(f"Connecting to database at {db_path}...")
    engine = create_engine(f"sqlite:///{db_path}")
    
    print("Loading data into the database table 'food_delivery_orders'...")
    df.to_sql('food_delivery_orders', con=engine, if_exists='replace', index=False)
    print("Data loaded successfully.")
    
    # Create indexes for optimal query speed
    index_queries = [
        "CREATE INDEX IF NOT EXISTS idx_customer_city ON food_delivery_orders(customer_city);",
        "CREATE INDEX IF NOT EXISTS idx_cuisine_type ON food_delivery_orders(cuisine_type);",
        "CREATE INDEX IF NOT EXISTS idx_order_status ON food_delivery_orders(order_status);",
        "CREATE INDEX IF NOT EXISTS idx_order_date ON food_delivery_orders(order_date);",
        "CREATE INDEX IF NOT EXISTS idx_restaurant_id ON food_delivery_orders(restaurant_id);"
    ]
    
    with engine.connect() as connection:
        for query in index_queries:
            connection.execute(text(query))
        connection.commit()
    print("Indexes created successfully.")

    # Validation queries
    print("\n--- Running Validation Queries ---")
    with engine.connect() as connection:
        result = connection.execute(text("SELECT COUNT(*) FROM food_delivery_orders")).fetchone()
        print(f"Total records in table: {result[0]}")
        
        print("\nSample records (first 3):")
        sample = pd.read_sql("SELECT * FROM food_delivery_orders LIMIT 3", con=engine)
        print(sample.to_string())
        
        print("\nRevenue by Order Status:")
        stats = pd.read_sql("""
            SELECT order_status, COUNT(*) as orders, 
                   ROUND(SUM(order_value), 2) as total_revenue
            FROM food_delivery_orders
            GROUP BY order_status
        """, con=engine)
        print(stats.to_string())
        
        result2 = connection.execute(text("PRAGMA table_info(food_delivery_orders)")).fetchall()
        print(f"\nTable has {len(result2)} columns.")
        
    print("\nDatabase setup complete!")

if __name__ == "__main__":
    main()
