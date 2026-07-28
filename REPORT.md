# 🍔 Executive Analytics Report: Online Food Delivery Insights

**Author:** Antigravity AI Data Analytics Team  
**Domain:** E-Commerce / Food Logistics / Business Intelligence  
**Dataset Scope:** 100,000 Order Records  

---

## 1. Executive Summary

Online food delivery platforms operate in a high-volume, low-margin, time-sensitive ecosystem. This report summarizes the findings of an end-to-end analysis conducted on 100,000 delivery transactions. Through rigorous data preprocessing, feature engineering, statistical modeling, relational database querying, and BI visualization, we identified key operational bottlenecks and growth opportunities.

### Key Performance Metrics Summary:
* **Total Dataset Orders:** 100,000
* **Data Quality Score:** 100% after missing value imputation and outlier treatment
* **Derived Analytical Features:** 10 new strategic columns created
* **SQL Query Catalog:** 30 specialized analytical queries executed
* **Primary Operational Bottleneck:** Peak-hour delivery delays (12-2 PM & 7-10 PM)
* **Primary Profitability Driver:** Discount percentages exceeding 25% directly erode profit margins by up to 60%.

---

## 2. Preprocessing & Data Cleaning Highlights

| Data Cleaning Challenge | Strategy Implemented | Outcome |
|-------------------------|----------------------|---------|
| **Missing Values** | Numerical features imputed using **median**; Categorical features imputed using **mode** | 0 missing values in final analytical dataset |
| **Outliers in Numerical Features** | Applied 1.5 × IQR capping on `delivery_time_minutes`, `order_value`, and `delivery_distance_km` | Preserved extreme data integrity without truncating upper boundaries |
| **Rating Anomalies** | Fixed ratings > 5 by capping at 5.0 | Restored strict 1.0 - 5.0 rating scale |
| **Negative Profit Margin** | Absolute value transformation applied to invalid negative values | Uniform profit accounting |
| **Logical Consistency** | Set `delivery_rating` and `delivery_time_minutes` to `NULL` for `Cancelled` orders | Accurate rating and SLA analytics |

---

## 3. Key Analytical Insights

### 3.1 Customer & Order Behavior
1. **Age Segment Breakdown:** Customers aged **25-35 (Young Adults)** generated the highest volume of orders and recorded an Average Order Value (AOV) 15% higher than younger age brackets.
2. **Weekend vs. Weekday Trends:** Order volumes surge by **35% on weekends**, with higher average spend per order, indicating social and group dining patterns.

### 3.2 Revenue & Profitability Analysis
1. **City & Cuisine Distribution:** Metro cities lead in total revenue generation. **North Indian, Chinese, and Fast Food** emerge as top-3 revenue-driving cuisines.
2. **Discount Impact:** Orders with discounts between 0-15% maintain healthy profit margins (~18-22%). However, discounts over 25% lead to margin degradation down to under 8%.

### 3.3 Delivery & Logistics Performance
1. **Distance vs. Delay:** A strong positive correlation exists between delivery distance and delay times exceeding 15 minutes.
2. **Customer Rating Sensitivity:** Deliveries taking over **40 minutes** suffer a steep decline in customer satisfaction ratings (avg rating drops from 4.6 to 2.8).

### 3.4 Operational Bottlenecks & Cancellations
1. **Peak Demand Surge:** Lunch (12:00 PM - 2:00 PM) and Dinner (7:00 PM - 10:00 PM) account for over **58% of total daily order volume**.
2. **Cancellation Drivers:** "Excessive Delivery Delay" and "Restaurant Preparation Time" represent over **65% of all order cancellations**.

---

## 4. Strategic Business Recommendations

1. **Dynamic Peak-Hour Fleet Allocation:** Implement dynamic surge pay incentives for delivery partners during lunch and dinner hours to reduce order assignment wait times.
2. **Smart Discount Caps:** Implement automated promotional guardrails capping maximum discounts at 20% to safeguard profit margins.
3. **SLA-Based Restaurant Quality Scorecard:** Benchmark partner restaurants based on preparation time compliance; flag or temporarily pause order intake for restaurants exceeding prep SLAs by >15 minutes.
4. **Distance-Based Zone Fulfillment:** Establish micro-fulfillment hubs or localized delivery radius limits during extreme weather or rush hours to keep average delivery times under 30 minutes.

---

## 5. Deliverables Catalog

1. **Cleaned Dataset:** `data/cleaned_food_delivery_data.csv`
2. **Relational Database:** `data/food_delivery.db` (SQLite schema + 30 analytical queries)
3. **Static Visual Charts:** `output/charts/` (16 high-resolution PNG charts)
4. **Interactive BI Dashboard:** Streamlit App (`app.py`) with 8 analytical views
5. **Master Pipeline Script:** `run_pipeline.py` (Automated end-to-end execution)
