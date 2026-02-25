/*create a new database*/
create database company;
/*use the database*/
USE company;
show tables;
select * from companies_info limit 0, 100;
/* check table structure(columns) in SQL or in python*/
describe companies_info;

/*new columns create*/
ALTER TABLE companies_info
ADD COLUMN YEAR INT;
/*update year*/
SET SQL_SAFE_UPDATES = 0;
UPDATE companies_info
SET YEAR = 2026;
/*update in the companies years*/
UPDATE companies_info
SET Company_Age_Years = 2026-2024
WHERE Company_Age_Years = 2024;

UPDATE companies_info
SET YEAR = 2026 - Company_Age_Years
WHERE YEAR;

select * from companies_info limit 0, 100;

/****Customer Requitement****/
/*1.show me the top 10 comoanies by revenue.*/
SELECT company_name, Avg_salary
FROM companies_info
ORDER BY Avg_salary desc
LIMIT 10;
/*2.costumer means Top 10 by Popularity(reviews)*/
select company_name, Total_reviews
from companies_info
order by Total_reviews desc limit 10;
/*3.Finds the company with highest,Lowest age and shows its industry And Company*/
SELECT company_name,industry, Company_Age_Years
FROM companies_info
ORDER BY Company_Age_Years DESC
LIMIT 10;

SELECT company_name,industry, Company_Age_Years
FROM companies_info
ORDER BY Company_Age_Years ASC
LIMIT 10;
/*3.Find the companies with more than 5000 employees. and top 10 companies*/
SELECT company_name,industry,Employees
FROM companies_info
ORDER BY Employees asc
limit 10;
SET SQL_SAFE_UPDATES = 0;
UPDATE companies_info
SET Employees =
CASE
    WHEN Employees = '1lakh' THEN '100000'
    WHEN Employees LIKE '%k' THEN REPLACE(Employees, 'k', '000')
    ELSE Employees
END;

SELECT company_name,industry,Employees
FROM companies_info
WHERE Employees > 5000
ORDER BY Employees DESC
limit 1, 100;

SELECT company_name,industry,Employees
FROM companies_info
ORDER BY Employees asc
limit 10;
/*4.what is the average revenue by industry?*/ 
SELECT industry, AVG(Avg_salary) AS Avg_salary
FROM companies_info
GROUP BY industry
ORDER BY Avg_salary DESC;
/*5.Show companies and AGE founded after 2015 that are still active.*/
SELECT company_name,Company_Age_Years,YEAR
FROM companies_info
WHERE YEAR >= 2015
ORDER BY YEAR asc;
/*6.Which City have the most companies*/
SELECT City, COUNT(*) AS total_companies
FROM companies_info
GROUP BY City
ORDER BY total_companies DESC;
/*7.Which industries have average employees greater than 500*/
SELECT industry, AVG(Employees) AS Employees
FROM companies_info
GROUP BY industry
HAVING Employees > 500
ORDER BY Employees DESC;
/*8.Show top 5 Oldest active companies.*/
SELECT company_name, Company_Age_Years,YEAR
FROM companies_info
ORDER BY Company_Age_Years desc
LIMIT 5;






