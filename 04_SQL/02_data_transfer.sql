


-- ==========================================
-- CSV DATA TRANSFER
-- ==========================================

-- Transfer data from test table to main table
-- Run this INSERT only once.

INSERT INTO ai_job_market_data (
    job_id, posting_date, work_year, job_title,
    job_title_canonical, ai_role_category, experience_level,
    employment_type, salary_usd, salary_currency, salary_basis,
    salary_band, company_location, region, employee_residence,
    remote_type, company_size, industry, ai_tools_required,
    yoy_demand_change, high_demand, ai_disruption_risk,
    data_source, data_note
)
SELECT
    job_id, posting_date, work_year, job_title,
    job_title_canonical, ai_role_category, experience_level,
    employment_type, salary_usd, salary_currency, salary_basis,
    salary_band, company_location, region, employee_residence,
    remote_type, company_size, industry, ai_tools_required,
    yoy_demand_change,
    CASE
        WHEN LOWER(TRIM(high_demand)) = 'true' THEN 1
        WHEN LOWER(TRIM(high_demand)) = 'false' THEN 0
    END,
    ai_disruption_risk, data_source, data_note
FROM ai_job_market_data_test;
