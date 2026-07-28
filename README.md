# 🍔 Online Food Delivery Analysis: Data-Driven Business Insights

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![SQLAlchemy](https://img.shields.io/badge/SQL-SQLite/MySQL-green.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

---

## 📌 Project Overview
Online food delivery platforms generate massive volumes of transactional and behavioral data across customers, restaurants, orders, logistics, and financial metrics. The goal of this project is to process real-world noisy food delivery data, perform end-to-end cleaning, engineer derived business metrics, store structured data in SQL databases, perform deep Exploratory Data Analysis (EDA), and present interactive business intelligence via a Streamlit Dashboard.

---

## 🛠️ Skills & Technologies Used
* **Data Processing & Analytics:** Python (`Pandas`, `NumPy`)
* **Data Preprocessing & Cleaning:** Outlier capping (IQR), missing value imputation, data type validation, logical consistency enforcement
* **Exploratory Data Analysis (EDA):** `Matplotlib`, `Seaborn`, `Plotly Express`
* **Relational Database Management:** SQL (`SQLite`, `SQLAlchemy`), Schema design, Indexing, Complex analytical queries
* **Business Intelligence & Dashboards:** `Streamlit`, Glassmorphic Dark UI, Interactive Filters
* **Domain Expertise:** E-Commerce, Food & Beverage Logistics, Supply Chain, Customer Analytics

---

## 🏗️ Project Architecture & Workflow
```
data demo/
├── README.md                          # Comprehensive documentation & setup guide
├── REPORT.md                          # Detailed analytical report & findings
├── requirements.txt                   # Dependency manifest
├── run_pipeline.py                    # Master orchestrator script
├── app.py                            # Interactive Streamlit BI Dashboard
├── data/
│   ├── raw_food_delivery_data.csv     # Raw downloaded dataset (100,000 orders)
│   ├── cleaned_food_delivery_data.csv # Cleaned & feature-engineered dataset
│   └── food_delivery.db              # SQLite relational database
├── src/
│   ├── data_loader.py                # Google Drive data ingestion
│   ├── data_cleaning.py              # Outlier, missing value, & noise handling
│   ├── feature_engineering.py        # 10 derived analytical metrics
│   ├── database_setup.py             # Schema application & SQLite loading
│   └── eda_analysis.py               # Generates 16 high-res EDA charts
├── sql/
│   ├── schema.sql                    # SQL table structure and indexes
│   └── business_queries.sql          # 30 business analytical queries
└── output/
    └── charts/                       # 16 visual EDA charts (PNG format)
```

---

## 🔄 Data Pipeline Steps

### Step 1: Data Collection & Ingestion (`src/data_loader.py`)
Downloads 100,000 real-world food delivery order records from Google Drive storage into `data/raw_food_delivery_data.csv`.

### Step 2: Data Cleaning & Noise Treatment (`src/data_cleaning.py`)
* **Missing Values:** Numeric features imputed with column median; categorical features imputed with mode.
* **Outlier Handling:** Applied 1.5 × IQR capping on numerical fields like `delivery_time_minutes`, `order_value`, and `delivery_distance_km`.
* **Invalid Value Correction:** Capped ratings > 5 to 5.0; converted negative profit margins using absolute values.
* **Logical Consistency:** Enforced null values for rating and delivery time when order status is `Cancelled`.
* **Categorical Standardization:** Applied Title case normalization and whitespace stripping.

### Step 3: Feature Engineering (`src/feature_engineering.py`)
Derived 10 high-value analytical features:
1. `order_day_type`: Categorizes orders into `Weekday` vs `Weekend`.
2. `order_month` & `order_day_of_week`: Extracted temporal attributes.
3. `order_hour` & `is_peak_hour`: Flags lunch (12-2 PM) and dinner (7-10 PM) peak windows.
4. `profit_margin_pct`: Calculated profit margin percentage `(profit_margin / order_value) * 100`.
5. `delivery_performance`: Categorized into `On-Time`, `Minor Delay`, and `Major Delay`.
6. `customer_age_group`: Segmented into `Youth (<25)`, `Young Adult (25-35)`, `Middle Aged (36-50)`, and `Senior (50+)`.
7. `delivery_speed_kmh`: Calculated logistics speed in km/h.
8. `order_value_category`: Tiered into `Low (<200)`, `Medium (200-500)`, `High (500-1000)`, and `Premium (1000+)`.

### Step 4: Database Storage (`src/database_setup.py` & `sql/`)
* Structured table created using `sql/schema.sql` with primary keys and index optimizations on `customer_city`, `cuisine_type`, `order_status`, and `order_date`.
* Loaded with `SQLAlchemy` into `data/food_delivery.db`.
* Contains 30 SQL queries in `sql/business_queries.sql` answering key business questions.

### Step 5: Exploratory Data Analysis (`src/eda_analysis.py`)
Generates 16 publication-quality dark-themed visual charts saved under `output/charts/`:
* Distribution of order values & delivery times
* Top cities and cuisines by revenue and volume
* Distance vs delivery delay correlation
* Cancellation reasons breakdown
* Correlation heatmap of numeric metrics
* Peak hour demand distribution

---

## 📊 Streamlit Business Intelligence Dashboard (`app.py`)

Run the interactive dashboard:
```bash
streamlit run app.py
```

### Dashboard Features:
1. **Glassmorphic KPI Cards:** Instant metrics for Total Orders, Revenue, AOV, Avg Delivery Time, Cancel Rate, Avg Rating, and Profit Margin %.
2. **Interactive Filters:** Date range, City, Cuisine, Order Status, Day Type, and Peak Hours.
3. **8 Specialized Analytical Tabs:**
   * 📊 **Executive Overview:** High-level trends and overall distributions.
   * 👤 **Customer Analytics:** Age breakdown, AOV spend analysis, top spending customers.
   * 💰 **Revenue & Profitability:** Monthly trends, discount impacts, revenue by cuisine.
   * 🚀 **Delivery Performance:** Delivery speed, delay distributions, city bottlenecks.
   * 🏪 **Restaurant Analytics:** Top rated restaurants, cancellation rate by restaurant.
   * ⚙️ **Operational Insights:** Hourly demand peaks, cancellation reasons, payment modes.
   * 📄 **Data Explorer:** Interactive grid with full CSV export functionality.
   * 🔍 **SQL Explorer:** Execute custom or 13+ predefined SQL queries directly in the UI.

---

## 🌐 Deployment Options

The project is pre-configured for seamless cloud and container deployment:
* 📄 **[DEPLOYMENT.md](file:///c:/Users/rahma/OneDrive/Desktop/data%20demo/DEPLOYMENT.md)** — Step-by-step instructions for Streamlit Cloud, Docker, Hugging Face, & Render.
* 🐳 **[Dockerfile](file:///c:/Users/rahma/OneDrive/Desktop/data%20demo/Dockerfile)** — Production Docker container setup.
* ⚙️ **[.streamlit/config.toml](file:///c:/Users/rahma/OneDrive/Desktop/data%20demo/.streamlit/config.toml)** — Custom theme and server settings.

---

## ⚡ How to Run the Complete Pipeline

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run End-to-End Automated Pipeline:**
   ```bash
   python run_pipeline.py
   ```

3. **Launch BI Dashboard:**
   ```bash
   streamlit run app.py
   ```


---

## 💡 Key Business Recommendations

1. **Logistics Optimization:** Cities with average delivery times exceeding 45 minutes require route optimization and localized fulfillment hubs during peak hours (12-2 PM & 7-10 PM).
2. **Discount Tiering:** Keep promotional discounts below 20% to prevent severe profit margin compression while maintaining high conversion.
3. **Cancellation Reduction:** Address top cancellation triggers (long wait times, restaurant prep delays) to reduce total revenue leak.
4. **Targeted Marketing:** Target Young Adults (25-35) with weekend meal bundle promotions as they represent the highest AOV segment.
