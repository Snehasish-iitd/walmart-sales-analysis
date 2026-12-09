# Walmart 10k Sales Analytics & Forecasting Pipeline

End-to-end data analytics and baseline machine learning pipeline built on the Kaggle Walmart 10k Sales dataset, using **Python**, **PostgreSQL**, **SQL**, **Seaborn**, and **Scikit-Learn**.

## Architecture
1. **ETL (`src/clean_and_load.py`):** Ingested 10,051 raw rows, removed 51 duplicates and 31 null records, parsed currency strings, engineered `total_sales`, and loaded 9,969 cleaned transactions into PostgreSQL (`walmart_analytics`).
2. **Business Analysis (`sql/analysis.sql`):** Queried PostgreSQL using `GROUP BY`, `CASE WHEN`, and Window Functions (`RANK() OVER`) to evaluate payment channels, category profitability, and shift-level footfall.
3. **Statistical EDA (`src/analyze_and_plot.py`):** Generated correlation heatmaps and distribution plots (`plots/`).
4. **Baseline ML (`src/predict_sales.py`):** Trained a Random Forest Regressor on non-leaking contextual features to predict order value.

## Key Findings
* **The Cash Paradox:** While Credit Cards and E-wallets account for ~82% of transactions, **Cash** generates the highest Average Order Value (**$143.88** vs. $114.85 for Credit Cards).
* **Profitability Split:** **Fashion accessories** ($192.3k profit) and **Home and lifestyle** ($192.2k profit) drive the majority of total profit, while **Food & beverages** and **Health & beauty** lead on average margin (**40.03%**).
* **Volume Over Ticket Price:** `quantity` correlates strongly with `total_sales` (**0.80**), whereas `unit_price` shows a moderate correlation (**0.53**). Customer `rating` shows near-zero correlation with spend (**0.11**).
* **Baseline Model:** Predicting `total_sales` purely from store, category, payment, and timing context yielded an **MAE of $69.06** and **$R^2$ of 0.154**, with `rating`, `hour`, and `day_of_week` as the top contextual predictors.