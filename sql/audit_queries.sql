USE audit_fraud_db;

-- 1. Total transactions
SELECT COUNT(*) AS Total_Transactions
FROM transactions;

-- 2. Financial summary
SELECT
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Transaction_Value,
    ROUND(SUM(Refund_Amount), 2) AS Total_Refund_Value,
    ROUND(AVG(Amount), 2) AS Average_Transaction_Value
FROM transactions;

-- 3. High-value transactions
SELECT COUNT(*) AS High_Value_Transactions
FROM transactions
WHERE Amount > 100000;

-- 4. Suspicious-hour transactions
SELECT COUNT(*) AS Suspicious_Hour_Transactions
FROM transactions
WHERE Hour < 6;

-- 5. Large refunds
SELECT COUNT(*) AS Large_Refund_Transactions
FROM transactions
WHERE Refund_Amount >= Amount * 0.8;

-- 6. Audit status
SELECT
    Audit_Status,
    COUNT(*) AS Transaction_Count
FROM transactions
GROUP BY Audit_Status;

-- 7. Fraud score
SELECT
    Fraud_Score,
    COUNT(*) AS Transaction_Count
FROM transactions
GROUP BY Fraud_Score
ORDER BY Fraud_Score;

-- 8. Review percentage
SELECT
    COUNT(*) AS Total_Transactions,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Percentage
FROM transactions;

-- 9. Branch analysis
SELECT
    Branch_ID,
    COUNT(*) AS Total_Transactions,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Rate
FROM transactions
GROUP BY Branch_ID
ORDER BY Review_Rate DESC;

-- 10. Employee analysis
SELECT
    Employee_ID,
    COUNT(*) AS Total_Transactions,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Rate
FROM transactions
GROUP BY Employee_ID
ORDER BY Review_Rate DESC;

-- 11. Payment method analysis
SELECT
    Payment_Method,
    COUNT(*) AS Total_Transactions,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Rate
FROM transactions
GROUP BY Payment_Method
ORDER BY Review_Rate DESC;

-- 12. Sale vs Refund
SELECT
    Transaction_Type,
    COUNT(*) AS Total_Transactions,
    SUM(Refund_Amount) AS Total_Refund,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Rate
FROM transactions
GROUP BY Transaction_Type;