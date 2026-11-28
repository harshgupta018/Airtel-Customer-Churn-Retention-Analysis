CREATE DATABASE airtel_churn;

USE airtel_churn;
SELECT * FROM airtel_sql;

-- SECTION 1: DATA EXPLORATION

-- Q1. How many total customers are present in the dataset?

SELECT COUNT(*) AS Total_Customers
FROM airtel_sql;


-- Q2. How many customers have churned and how many have stayed?

SELECT
    Churn,
    COUNT(*) AS Customer_Count
FROM airtel_sql
GROUP BY Churn;


-- Q3. What is the overall customer churn rate?

SELECT
    COUNT(CASE WHEN Churn = 'Yes' THEN 1 END) * 100.0
    / COUNT(*) AS Churn_Rate_Percentage
FROM airtel_sql;


-- Q4. Are there any duplicate customer IDs?

SELECT
    customerID,
    COUNT(*) AS Duplicate_Count
FROM airtel_sql
GROUP BY customerID
HAVING COUNT(*) > 1;


-- Q5. What is the distribution of customers by gender?

SELECT
    gender,
    COUNT(*) AS Customer_Count
FROM airtel_sql
GROUP BY gender;


-- SECTION 2: CUSTOMER DEMOGRAPHICS ANALYSIS

-- Q6. How many senior citizens are present in the dataset?

SELECT
    SeniorCitizen,
    COUNT(*) AS Customer_Count
FROM airtel_sql
GROUP BY SeniorCitizen;


-- Q7. What is the churn rate among senior citizens versus non-senior citizens?

SELECT
    SeniorCitizen,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY SeniorCitizen;


-- Q8. Does having a partner affect customer churn?

SELECT
    Partner,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY Partner;


-- Q9. Does having dependents affect customer churn?

SELECT
    Dependents,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY Dependents;


-- SECTION 3: SERVICE ANALYSIS

-- Q10. Which internet service type has the highest churn rate?

SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY InternetService
ORDER BY Churn_Rate DESC;


-- Q11. Does subscribing to TechSupport reduce customer churn?

SELECT
    TechSupport,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY TechSupport
ORDER BY Churn_Rate DESC;


-- Q12. Does OnlineSecurity subscription influence churn?

SELECT
    OnlineSecurity,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY OnlineSecurity
ORDER BY Churn_Rate DESC;


-- Q13. What is the churn rate across different contract types?

SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY Contract
ORDER BY Churn_Rate DESC;


-- Q14. Which payment method has the highest customer churn?

SELECT
    PaymentMethod,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY PaymentMethod
ORDER BY Churn_Rate DESC;


-- Q15. Does PaperlessBilling have any relationship with churn?

SELECT
    PaperlessBilling,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate
FROM airtel_sql
GROUP BY PaperlessBilling
ORDER BY Churn_Rate DESC;


-- SECTION 4: FINANCIAL ANALYSIS

-- Q16. What is the average monthly charge for churned and retained customers?

SELECT
    Churn,
    AVG(MonthlyCharges) AS Average_Monthly_Charges
FROM airtel_sql
GROUP BY Churn;


-- Q17. Do customers paying higher monthly charges churn more?

SELECT
    CASE
        WHEN MonthlyCharges < 35 THEN 'Low Charges'
        WHEN MonthlyCharges < 70 THEN 'Medium Charges'
        ELSE 'High Charges'
    END AS Charge_Category,

    COUNT(*) AS Total_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate

FROM airtel_sql

GROUP BY
    CASE
        WHEN MonthlyCharges < 35 THEN 'Low Charges'
        WHEN MonthlyCharges < 70 THEN 'Medium Charges'
        ELSE 'High Charges'
    END

ORDER BY Churn_Rate DESC;


-- Q18. What is the average tenure of churned and retained customers?

SELECT
    Churn,
    AVG(CAST(tenure AS FLOAT)) AS Average_Tenure_Months
FROM airtel_sql
GROUP BY Churn;


-- SECTION 5: ADVANCED CUSTOMER ANALYSIS

-- Q19. Which tenure group has the highest churn rate?

SELECT
    CASE
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '49+ Months'
    END AS Tenure_Group,

    COUNT(*) AS Total_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate

FROM airtel_sql

GROUP BY
    CASE
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '49+ Months'
    END

ORDER BY Churn_Rate DESC;


-- Q20. Which customer segment combines high monthly charges with high churn?

SELECT
    InternetService,
    Contract,
    COUNT(*) AS Total_Customers,
    AVG(MonthlyCharges) AS Average_Monthly_Charges,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*) AS Churn_Rate

FROM airtel_sql

GROUP BY InternetService, Contract

ORDER BY Churn_Rate DESC;
