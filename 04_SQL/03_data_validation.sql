
-- ==========================================
-- DATA VALIDATION
-- ==========================================

-- 1. Check total records
SELECT COUNT(*) AS total_records
FROM ai_job_market_data;

-- 2. Check unique job IDs
SELECT COUNT(DISTINCT job_id) AS unique_job_ids
FROM ai_job_market_data;

-- 3. Check NULL values in important columns
SELECT
    COUNT(*) AS total_records,
    COUNT(posting_date) AS valid_posting_dates,
    COUNT(salary_usd) AS valid_salaries,
    COUNT(job_title) AS valid_job_titles
FROM ai_job_market_data;

-- 4. Check high demand distribution
SELECT
    high_demand,
    COUNT(*) AS total
FROM ai_job_market_data
GROUP BY high_demand;

-- 5. Check table structure
DESCRIBE ai_job_market_data;
