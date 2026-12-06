-- Q1. Count job records by year

SELECT
    work_year,
    COUNT(*) AS total_jobs
FROM ai_job_market_data
GROUP BY work_year
ORDER BY work_year;


-- Q.2 
SELECT
    experience_level,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY experience_level
ORDER BY average_salary DESC;



-- Q3
SELECT
    ai_role_category,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY ai_role_category
ORDER BY average_salary DESC;


-- Q4.
SELECT
    job_title,
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY job_title
HAVING COUNT(*) >= 10
ORDER BY average_salary DESC
LIMIT 10;


-- Q5.
SELECT
    experience_level,
    COUNT(*) AS total_jobs
FROM ai_job_market_data
GROUP BY experience_level
ORDER BY total_jobs DESC;


-- Q.6
SELECT
    employment_type,
    COUNT(*) AS total_jobs
FROM ai_job_market_data
GROUP BY employment_type
ORDER BY total_jobs DESC;


-- Q7.
SELECT
    remote_type,
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY remote_type
ORDER BY total_jobs DESC;


-- Q8.
SELECT
    company_size,
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY company_size
ORDER BY average_salary DESC;


-- Q 9.
SELECT
    company_location,
    COUNT(*) AS total_jobs
FROM ai_job_market_data
GROUP BY company_location
ORDER BY total_jobs DESC
LIMIT 10;


-- Q 10
SELECT
    industry,
    COUNT(*) AS total_jobs
FROM ai_job_market_data
WHERE industry != 'Unknown'
GROUP BY industry
ORDER BY total_jobs DESC
LIMIT 10;


-- Q.11
SELECT
    high_demand,
    COUNT(*) AS total_jobs,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ai_job_market_data),
        2
    ) AS percentage
FROM ai_job_market_data
GROUP BY high_demand
ORDER BY high_demand DESC;


-- Q.12
SELECT
    ai_role_category,
    COUNT(*) AS total_jobs,
    SUM(high_demand = 1) AS high_demand_jobs,
    ROUND(
        SUM(high_demand = 1) * 100.0 / COUNT(*),
        2
    ) AS high_demand_percentage
FROM ai_job_market_data
GROUP BY ai_role_category
ORDER BY high_demand_percentage DESC;


-- Q.13
SELECT
    ai_disruption_risk,
    COUNT(*) AS total_jobs,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ai_job_market_data),
        2
    ) AS percentage
FROM ai_job_market_data
GROUP BY ai_disruption_risk
ORDER BY total_jobs DESC;


-- Q.14
SELECT
    TRIM(skill) AS skill,
    COUNT(*) AS skill_count
FROM ai_job_market_data,
JSON_TABLE(
    CONCAT(
        '["',
        REPLACE(
            REPLACE(ai_tools_required, '"', '\\"'),
            ',',
            '","'
        ),
        '"]'
    ),
    '$[*]' COLUMNS (
        skill VARCHAR(100) PATH '$'
    )
) AS skills
WHERE TRIM(skill) <> ''
GROUP BY TRIM(skill)
ORDER BY skill_count DESC
LIMIT 15;



-- Q.15
SELECT
    work_year,
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_usd), 2) AS average_salary
FROM ai_job_market_data
GROUP BY work_year
ORDER BY work_year;
