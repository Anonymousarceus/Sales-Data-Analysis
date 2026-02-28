-- ============================================================================
-- SALES DATA ANALYSIS — SQL QUERIES
-- ============================================================================
-- Database: MySQL / PostgreSQL compatible
-- Dataset: 50,000+ sales transaction records
-- ============================================================================

-- ────────────────────────────────────────────────────────────────────────────
-- 1. SCHEMA SETUP
-- ────────────────────────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS sales (
    Order_ID          VARCHAR(15)  PRIMARY KEY,
    Order_Date        DATE         NOT NULL,
    Customer_ID       VARCHAR(15)  NOT NULL,
    Customer_Segment  VARCHAR(20),
    Region            VARCHAR(20),
    Product_Category  VARCHAR(30),
    Product_Name      VARCHAR(50),
    Quantity          INT,
    Unit_Price        DECIMAL(10,2),
    Discount          DECIMAL(4,2),
    Sales_Amount      DECIMAL(12,2),
    Profit            DECIMAL(12,2),
    Ship_Mode         VARCHAR(20),
    Year              INT,
    Month             INT,
    Quarter           INT,
    Day_of_Week       VARCHAR(15)
);

-- If loading from CSV:
-- LOAD DATA INFILE '/path/to/sales_data.csv'
-- INTO TABLE sales
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;


-- ────────────────────────────────────────────────────────────────────────────
-- 2. BASIC AGGREGATION QUERIES
-- ────────────────────────────────────────────────────────────────────────────

-- 2a. Total Revenue, Profit, and Order Count
SELECT
    COUNT(*)                    AS total_orders,
    SUM(Sales_Amount)           AS total_revenue,
    SUM(Profit)                 AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales_Amount) * 100, 2) AS profit_margin_pct,
    ROUND(AVG(Sales_Amount), 2) AS avg_order_value
FROM sales;


-- 2b. Revenue by Year
SELECT
    Year,
    COUNT(*)                    AS orders,
    SUM(Sales_Amount)           AS revenue,
    SUM(Profit)                 AS profit,
    ROUND(AVG(Sales_Amount), 2) AS avg_order_value
FROM sales
GROUP BY Year
ORDER BY Year;


-- 2c. Monthly Revenue Trends
SELECT
    Year,
    Month,
    SUM(Sales_Amount) AS monthly_revenue,
    SUM(Profit)       AS monthly_profit,
    COUNT(*)          AS order_count
FROM sales
GROUP BY Year, Month
ORDER BY Year, Month;


-- ────────────────────────────────────────────────────────────────────────────
-- 3. TOP 10 BEST-SELLING PRODUCTS
-- ────────────────────────────────────────────────────────────────────────────

SELECT
    Product_Name,
    Product_Category,
    SUM(Quantity)     AS total_units_sold,
    SUM(Sales_Amount) AS total_revenue,
    SUM(Profit)       AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales_Amount) * 100, 2) AS margin_pct
FROM sales
GROUP BY Product_Name, Product_Category
ORDER BY total_revenue DESC
LIMIT 10;


-- ────────────────────────────────────────────────────────────────────────────
-- 4. REGIONAL PERFORMANCE ANALYSIS
-- ────────────────────────────────────────────────────────────────────────────

-- 4a. Regional Performance Summary
SELECT
    Region,
    COUNT(*)          AS orders,
    SUM(Sales_Amount) AS revenue,
    SUM(Profit)       AS profit,
    ROUND(SUM(Profit)/SUM(Sales_Amount)*100, 2) AS margin_pct,
    COUNT(DISTINCT Customer_ID) AS unique_customers
FROM sales
GROUP BY Region
ORDER BY revenue DESC;


-- 4b. Regional Performance Ranking (Window Function)
SELECT
    Region,
    Year,
    SUM(Sales_Amount) AS revenue,
    RANK() OVER (PARTITION BY Year ORDER BY SUM(Sales_Amount) DESC) AS revenue_rank
FROM sales
GROUP BY Region, Year
ORDER BY Year, revenue_rank;


-- ────────────────────────────────────────────────────────────────────────────
-- 5. CUSTOMER CONTRIBUTION ANALYSIS
-- ────────────────────────────────────────────────────────────────────────────

-- 5a. Top 20 Customers by Revenue
SELECT
    Customer_ID,
    Customer_Segment,
    COUNT(*)          AS total_orders,
    SUM(Sales_Amount) AS lifetime_revenue,
    SUM(Profit)       AS lifetime_profit,
    ROUND(AVG(Sales_Amount), 2) AS avg_order_value
FROM sales
GROUP BY Customer_ID, Customer_Segment
ORDER BY lifetime_revenue DESC
LIMIT 20;


-- 5b. Revenue by Customer Segment
SELECT
    Customer_Segment,
    COUNT(DISTINCT Customer_ID) AS customers,
    COUNT(*)                    AS orders,
    SUM(Sales_Amount)           AS revenue,
    SUM(Profit)                 AS profit,
    ROUND(AVG(Sales_Amount), 2) AS avg_order
FROM sales
GROUP BY Customer_Segment
ORDER BY revenue DESC;


-- 5c. Customer Segment Contribution with Running Total (Window Function)
SELECT
    Customer_Segment,
    SUM(Sales_Amount) AS segment_revenue,
    ROUND(SUM(Sales_Amount) * 100.0 /
          SUM(SUM(Sales_Amount)) OVER (), 2) AS pct_of_total,
    SUM(SUM(Sales_Amount)) OVER (ORDER BY SUM(Sales_Amount) DESC) AS running_total
FROM sales
GROUP BY Customer_Segment
ORDER BY segment_revenue DESC;


-- ────────────────────────────────────────────────────────────────────────────
-- 6. PRODUCT CATEGORY ANALYSIS
-- ────────────────────────────────────────────────────────────────────────────

-- 6a. Category Performance
SELECT
    Product_Category,
    COUNT(*)          AS orders,
    SUM(Quantity)     AS units_sold,
    SUM(Sales_Amount) AS revenue,
    SUM(Profit)       AS profit,
    ROUND(SUM(Profit)/SUM(Sales_Amount)*100, 2) AS margin_pct
FROM sales
GROUP BY Product_Category
ORDER BY revenue DESC;


-- 6b. Products with Above-Average Revenue (Subquery)
SELECT
    Product_Name,
    Product_Category,
    SUM(Sales_Amount) AS revenue
FROM sales
GROUP BY Product_Name, Product_Category
HAVING SUM(Sales_Amount) > (
    SELECT AVG(total_rev)
    FROM (
        SELECT SUM(Sales_Amount) AS total_rev
        FROM sales
        GROUP BY Product_Name
    ) AS product_revenues
)
ORDER BY revenue DESC;


-- ────────────────────────────────────────────────────────────────────────────
-- 7. WINDOW FUNCTIONS — ADVANCED ANALYTICS
-- ────────────────────────────────────────────────────────────────────────────

-- 7a. Monthly Revenue with Running Total & Month-over-Month Growth
SELECT
    Year,
    Month,
    monthly_revenue,
    SUM(monthly_revenue) OVER (PARTITION BY Year ORDER BY Month) AS ytd_revenue,
    LAG(monthly_revenue) OVER (ORDER BY Year, Month) AS prev_month_revenue,
    ROUND(
        (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY Year, Month))
        / LAG(monthly_revenue) OVER (ORDER BY Year, Month) * 100, 2
    ) AS mom_growth_pct
FROM (
    SELECT Year, Month, SUM(Sales_Amount) AS monthly_revenue
    FROM sales
    GROUP BY Year, Month
) AS monthly
ORDER BY Year, Month;


-- 7b. Top Products per Category (ROW_NUMBER)
SELECT *
FROM (
    SELECT
        Product_Category,
        Product_Name,
        SUM(Sales_Amount) AS revenue,
        ROW_NUMBER() OVER (
            PARTITION BY Product_Category
            ORDER BY SUM(Sales_Amount) DESC
        ) AS rn
    FROM sales
    GROUP BY Product_Category, Product_Name
) ranked
WHERE rn <= 3
ORDER BY Product_Category, rn;


-- 7c. Revenue Percentile per Customer (NTILE)
SELECT
    Customer_ID,
    SUM(Sales_Amount) AS total_revenue,
    NTILE(4) OVER (ORDER BY SUM(Sales_Amount) DESC) AS revenue_quartile
FROM sales
GROUP BY Customer_ID
ORDER BY total_revenue DESC;


-- ────────────────────────────────────────────────────────────────────────────
-- 8. DISCOUNT IMPACT ANALYSIS
-- ────────────────────────────────────────────────────────────────────────────

SELECT
    CASE
        WHEN Discount = 0    THEN 'No Discount'
        WHEN Discount <= 0.10 THEN '1-10%'
        WHEN Discount <= 0.20 THEN '11-20%'
        ELSE '21-30%'
    END AS discount_band,
    COUNT(*)          AS orders,
    SUM(Sales_Amount) AS revenue,
    SUM(Profit)       AS profit,
    ROUND(AVG(Profit), 2)   AS avg_profit,
    ROUND(SUM(Profit)/SUM(Sales_Amount)*100, 2) AS margin_pct
FROM sales
GROUP BY discount_band
ORDER BY margin_pct DESC;


-- ────────────────────────────────────────────────────────────────────────────
-- 9. SHIPPING MODE ANALYSIS
-- ────────────────────────────────────────────────────────────────────────────

SELECT
    Ship_Mode,
    COUNT(*)          AS orders,
    SUM(Sales_Amount) AS revenue,
    ROUND(AVG(Sales_Amount), 2) AS avg_order_value,
    ROUND(SUM(Profit)/SUM(Sales_Amount)*100, 2) AS margin_pct
FROM sales
GROUP BY Ship_Mode
ORDER BY revenue DESC;


-- ────────────────────────────────────────────────────────────────────────────
-- 10. QUARTERLY YEAR-OVER-YEAR COMPARISON
-- ────────────────────────────────────────────────────────────────────────────

SELECT
    q1.Quarter,
    q1.Year  AS year_1,
    q1.revenue AS revenue_y1,
    q2.Year  AS year_2,
    q2.revenue AS revenue_y2,
    ROUND((q2.revenue - q1.revenue) / q1.revenue * 100, 2) AS yoy_growth_pct
FROM (
    SELECT Year, Quarter, SUM(Sales_Amount) AS revenue
    FROM sales
    GROUP BY Year, Quarter
) q1
INNER JOIN (
    SELECT Year, Quarter, SUM(Sales_Amount) AS revenue
    FROM sales
    GROUP BY Year, Quarter
) q2
ON q1.Quarter = q2.Quarter AND q2.Year = q1.Year + 1
ORDER BY q1.Quarter, q1.Year;


-- ────────────────────────────────────────────────────────────────────────────
-- 11. HIGH-VALUE CUSTOMERS WHO HAVE NOT ORDERED RECENTLY (LEFT JOIN pattern)
-- ────────────────────────────────────────────────────────────────────────────

-- Create a view of recent customers (last 6 months of data)
-- then LEFT JOIN to find high-value customers absent from recent orders

SELECT
    hv.Customer_ID,
    hv.lifetime_revenue,
    recent.last_order_date
FROM (
    SELECT Customer_ID, SUM(Sales_Amount) AS lifetime_revenue
    FROM sales
    GROUP BY Customer_ID
    HAVING SUM(Sales_Amount) > (
        SELECT AVG(cust_rev)
        FROM (SELECT SUM(Sales_Amount) AS cust_rev FROM sales GROUP BY Customer_ID) cr
    )
) hv
LEFT JOIN (
    SELECT Customer_ID, MAX(Order_Date) AS last_order_date
    FROM sales
    GROUP BY Customer_ID
) recent ON hv.Customer_ID = recent.Customer_ID
WHERE recent.last_order_date < (SELECT MAX(Order_Date) FROM sales) - INTERVAL '180 days'
ORDER BY hv.lifetime_revenue DESC
LIMIT 25;


-- ────────────────────────────────────────────────────────────────────────────
-- 12. REVENUE OPTIMIZATION OPPORTUNITIES
-- ────────────────────────────────────────────────────────────────────────────

-- Products with high volume but low margin → pricing optimization candidates
SELECT
    Product_Name,
    Product_Category,
    SUM(Quantity)     AS units_sold,
    SUM(Sales_Amount) AS revenue,
    ROUND(SUM(Profit)/SUM(Sales_Amount)*100, 2) AS margin_pct
FROM sales
GROUP BY Product_Name, Product_Category
HAVING SUM(Quantity) > (SELECT AVG(q) FROM (SELECT SUM(Quantity) AS q FROM sales GROUP BY Product_Name) t)
   AND SUM(Profit)/SUM(Sales_Amount) < 0.15
ORDER BY units_sold DESC;
