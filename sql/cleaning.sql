USE audit_fraud_db;

-- 1. Check total transactions
SELECT COUNT(*) AS Total_Transactions
FROM transactions;

-- 2. Check missing Transaction IDs
SELECT COUNT(*) AS Missing_Transaction_IDs
FROM transactions
WHERE Transaction_ID IS NULL
   OR Transaction_ID = '';

-- 3. Check missing Customer IDs
SELECT COUNT(*) AS Missing_Customer_IDs
FROM transactions
WHERE Customer_ID IS NULL
   OR Customer_ID = '';

-- 4. Check missing Employee IDs
SELECT COUNT(*) AS Missing_Employee_IDs
FROM transactions
WHERE Employee_ID IS NULL
   OR Employee_ID = '';

-- 5. Check missing Branch IDs
SELECT COUNT(*) AS Missing_Branch_IDs
FROM transactions
WHERE Branch_ID IS NULL
   OR Branch_ID = '';

-- 6. Check missing Amounts
SELECT COUNT(*) AS Missing_Amounts
FROM transactions
WHERE Amount IS NULL;

-- 7. Check negative transaction amounts
SELECT COUNT(*) AS Negative_Amounts
FROM transactions
WHERE Amount < 0;

-- 8. Check zero transaction amounts
SELECT COUNT(*) AS Zero_Amounts
FROM transactions
WHERE Amount = 0;

-- 9. Check negative refunds
SELECT COUNT(*) AS Negative_Refunds
FROM transactions
WHERE Refund_Amount < 0;

-- 10. Check duplicate Transaction IDs
SELECT
    Transaction_ID,
    COUNT(*) AS Duplicate_Count
FROM transactions
GROUP BY Transaction_ID
HAVING COUNT(*) > 1;