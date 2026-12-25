CREATE DATABASE IF NOT EXISTS fraudshield;
USE fraudshield;

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id BIGINT NOT NULL AUTO_INCREMENT,
    transaction_time DOUBLE NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    fraud_probability DECIMAL(8, 7) NOT NULL,
    predicted_result ENUM('Fraud', 'Legitimate') NOT NULL,
    actual_result ENUM('Fraud', 'Legitimate') NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (transaction_id),
    INDEX idx_fraud_probability (fraud_probability),
    INDEX idx_predicted_result (predicted_result),
    INDEX idx_actual_result (actual_result)
);
