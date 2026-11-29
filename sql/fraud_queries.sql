USE audit_fraud_db;

-- 1. High-value transactions
SELECT
    Transaction_ID,
    Date,
    Time,
    Customer_ID,
    Employee_ID,
    Branch_ID,
    Amount,
    Fraud_Score,
    Audit_Status
FROM transactions
WHERE High_Value = TRUE
ORDER BY Amount DESC;


-- 2. Suspicious-hour transactions
SELECT
    Transaction_ID,
    Date,
    Time,
    Customer_ID,
    Employee_ID,
    Branch_ID,
    Amount,
    Hour,
    Fraud_Score
FROM transactions
WHERE Suspicious_Hour = TRUE
ORDER BY Hour, Amount DESC;


-- 3. Large-refund transactions
SELECT
    Transaction_ID,
    Date,
    Customer_ID,
    Employee_ID,
    Branch_ID,
    Amount,
    Refund_Amount,
    Fraud_Score
FROM transactions
WHERE Large_Refund = TRUE
ORDER BY Refund_Amount DESC;


-- 4. Transactions with maximum fraud score
SELECT
    Transaction_ID,
    Date,
    Time,
    Customer_ID,
    Employee_ID,
    Branch_ID,
    Amount,
    Refund_Amount,
    Fraud_Score,
    Audit_Status
FROM transactions
WHERE Fraud_Score = 3
ORDER BY Amount DESC;


-- 5. High-value + large-refund transactions
SELECT
    Transaction_ID,
    Date,
    Employee_ID,
    Branch_ID,
    Amount,
    Refund_Amount,
    Fraud_Score
FROM transactions
WHERE High_Value = TRUE
AND Large_Refund = TRUE
ORDER BY Amount DESC;


-- 6. High-value + suspicious-hour transactions
SELECT
    Transaction_ID,
    Date,
    Time,
    Employee_ID,
    Branch_ID,
    Amount,
    Fraud_Score
FROM transactions
WHERE High_Value = TRUE
AND Suspicious_Hour = TRUE
ORDER BY Amount DESC;


-- 7. All transactions requiring review
SELECT
    Transaction_ID,
    Date,
    Time,
    Customer_ID,
    Employee_ID,
    Branch_ID,
    Amount,
    Refund_Amount,
    Fraud_Score,
    Audit_Status
FROM transactions
WHERE Audit_Status = 'Review'
ORDER BY Fraud_Score DESC, Amount DESC;


-- 8. Top employees by review rate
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
ORDER BY Review_Rate DESC
LIMIT 10;


-- 9. Top branches by review rate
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
ORDER BY Review_Rate DESC
LIMIT 10;


-- 10. Review transactions by payment method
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


-- 11. Review transactions by transaction type
SELECT
    Transaction_Type,
    COUNT(*) AS Total_Transactions,
    SUM(Audit_Status = 'Review') AS Review_Transactions,
    ROUND(
        SUM(Audit_Status = 'Review') * 100.0 / COUNT(*),
        2
    ) AS Review_Rate
FROM transactions
GROUP BY Transaction_Type
ORDER BY Review_Rate DESC;


-- 12. Highest-value transactions requiring investigation
SELECT
    Transaction_ID,
    Date,
    Employee_ID,
    Branch_ID,
    Amount,
    Refund_Amount,
    Fraud_Score
FROM transactions
WHERE Audit_Status = 'Review'
ORDER BY Amount DESC
LIMIT 20;