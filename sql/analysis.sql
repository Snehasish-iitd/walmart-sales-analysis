-- 1. Payment Method Breakdown: Transactions, Total Revenue & Avg Basket Size
SELECT 
    payment_method,
    COUNT(*) AS total_transactions,
    SUM(quantity) AS total_items_sold,
    ROUND(SUM(total_sales)::numeric, 2) AS total_revenue,
    ROUND(AVG(total_sales)::numeric, 2) AS avg_order_value
FROM walmart_sales
GROUP BY payment_method
ORDER BY total_revenue DESC;

-- 2. Highest-Rated Category per Branch (Window Function: RANK)
WITH category_ratings AS (
    SELECT 
        branch,
        category,
        ROUND(AVG(rating)::numeric, 2) AS avg_rating,
        RANK() OVER(PARTITION BY branch ORDER BY AVG(rating) DESC) AS rnk
    FROM walmart_sales
    GROUP BY branch, category
)
SELECT branch, category, avg_rating
FROM category_ratings
WHERE rnk = 1
ORDER BY branch
LIMIT 15;

-- 3. Busiest Day of the Week per Branch (Date Extraction + Window Function)
WITH daily_traffic AS (
    SELECT 
        branch,
        TO_CHAR(date, 'Day') AS day_name,
        COUNT(*) AS num_transactions,
        RANK() OVER(PARTITION BY branch ORDER BY COUNT(*) DESC) AS rnk
    FROM walmart_sales
    GROUP BY branch, TO_CHAR(date, 'Day')
)
SELECT branch, TRIM(day_name) AS peak_day, num_transactions
FROM daily_traffic
WHERE rnk = 1
ORDER BY num_transactions DESC
LIMIT 15;

-- 4. Category Profitability & Margin Analysis
SELECT 
    category,
    ROUND(SUM(total_sales)::numeric, 2) AS total_revenue,
    ROUND(SUM(total_sales * profit_margin)::numeric, 2) AS total_profit,
    ROUND(AVG(profit_margin * 100)::numeric, 2) AS avg_margin_pct
FROM walmart_sales
GROUP BY category
ORDER BY total_profit DESC;

-- 5. Shift-Based Footfall Analysis (Morning vs Afternoon vs Evening)
SELECT 
    branch,
    CASE 
        WHEN EXTRACT(HOUR FROM time::time) < 12 THEN 'Morning'
        WHEN EXTRACT(HOUR FROM time::time) BETWEEN 12 AND 17 THEN 'Afternoon'
        ELSE 'Evening'
    END AS shift,
    COUNT(*) AS total_invoices,
    ROUND(SUM(total_sales)::numeric, 2) AS shift_revenue
FROM walmart_sales
GROUP BY branch, shift
ORDER BY branch, total_invoices DESC
LIMIT 18;