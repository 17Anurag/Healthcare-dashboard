-- ============================================
-- Healthcare Data Analysis - SQL Queries
-- ============================================

-- 1. Total patients per diagnosis
SELECT 
    diagnosis,
    COUNT(*) AS total_patients,
    ROUND(AVG(treatment_cost), 2) AS avg_cost,
    SUM(CASE WHEN outcome = 'Recovered' THEN 1 ELSE 0 END) AS recovered,
    SUM(CASE WHEN outcome = 'Deceased' THEN 1 ELSE 0 END) AS deceased
FROM patients
GROUP BY diagnosis
ORDER BY total_patients DESC;

-- 2. Average length of stay per department
SELECT 
    department,
    ROUND(AVG(JULIANDAY(discharge_date) - JULIANDAY(admission_date)), 1) AS avg_stay_days,
    COUNT(*) AS total_admissions
FROM patients
GROUP BY department
ORDER BY avg_stay_days DESC;

-- 3. Readmission rate by diagnosis
SELECT 
    diagnosis,
    COUNT(*) AS total,
    SUM(CASE WHEN readmitted = 'Yes' THEN 1 ELSE 0 END) AS readmissions,
    ROUND(100.0 * SUM(CASE WHEN readmitted = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS readmission_rate_pct
FROM patients
GROUP BY diagnosis
ORDER BY readmission_rate_pct DESC;

-- 4. Monthly admissions trend
SELECT 
    STRFTIME('%Y-%m', admission_date) AS month,
    COUNT(*) AS admissions,
    ROUND(SUM(treatment_cost), 2) AS total_cost
FROM patients
GROUP BY month
ORDER BY month;

-- 5. Cost analysis by age group
SELECT 
    CASE 
        WHEN age < 30 THEN 'Under 30'
        WHEN age BETWEEN 30 AND 49 THEN '30-49'
        WHEN age BETWEEN 50 AND 64 THEN '50-64'
        ELSE '65+'
    END AS age_group,
    COUNT(*) AS patients,
    ROUND(AVG(treatment_cost), 2) AS avg_cost,
    ROUND(MAX(treatment_cost), 2) AS max_cost
FROM patients
GROUP BY age_group
ORDER BY avg_cost DESC;

-- 6. Gender breakdown per department
SELECT 
    department,
    gender,
    COUNT(*) AS count,
    ROUND(AVG(treatment_cost), 2) AS avg_cost
FROM patients
GROUP BY department, gender
ORDER BY department, gender;
