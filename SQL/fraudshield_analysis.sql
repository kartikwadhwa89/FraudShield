
USE fraudshield;

-- 1. Total transactions
SELECT COUNT(*) AS total_transactions
FROM transactions;

-- 2. Actual fraud vs legitimate transactions
SELECT actual_result, COUNT(*) AS transaction_count
FROM transactions
GROUP BY actual_result;

-- 3. Actual vs predicted results
SELECT
    actual_result,
    predicted_result,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY actual_result, predicted_result
ORDER BY actual_result, predicted_result;

-- 4. High-risk transactions
SELECT *
FROM transactions
WHERE fraud_probability >= 0.70
ORDER BY fraud_probability DESC;

-- 5. Average fraud probability and transaction amount
SELECT
    predicted_result,
    COUNT(*) AS transaction_count,
    ROUND(AVG(fraud_probability) * 100, 2) AS avg_fraud_probability_percent,
    ROUND(AVG(amount), 2) AS avg_transaction_amount
FROM transactions
GROUP BY predicted_result;
