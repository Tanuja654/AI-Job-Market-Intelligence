
-- ==========================================
-- PROJECT: AI JOB MARKET INTELLIGENCE
-- DATABASE AND TABLE SETUP
-- ==========================================

CREATE DATABASE IF NOT EXISTS ai_job_market;

USE ai_job_market;

SELECT DATABASE();

-- Create the main table

CREATE TABLE IF NOT EXISTS ai_job_market_data (
    job_id VARCHAR(50) PRIMARY KEY,
    posting_date DATE,
    work_year INT,
    job_title VARCHAR(255),
    job_title_canonical VARCHAR(255),
    ai_role_category VARCHAR(100),
    experience_level VARCHAR(50),
    employment_type VARCHAR(50),
    salary_usd DECIMAL(12,2),
    salary_currency VARCHAR(10),
    salary_basis VARCHAR(50),
    salary_band VARCHAR(50),
    company_location VARCHAR(100),
    region VARCHAR(100),
    employee_residence VARCHAR(100),
    remote_type VARCHAR(50),
    company_size VARCHAR(50),
    industry VARCHAR(150),
    ai_tools_required TEXT,
    yoy_demand_change DECIMAL(6,2),
    high_demand BOOLEAN,
    ai_disruption_risk VARCHAR(50),
    data_source VARCHAR(255),
    data_note VARCHAR(255)
);

-- Check table creation
SHOW TABLES;

DESCRIBE ai_job_market_data;
