-- Calories Burnt Prediction App — Database Schema
-- Run this file to recreate the full database structure from scratch.

CREATE DATABASE IF NOT EXISTS calories_app;
USE calories_app;

CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    weight_kg FLOAT,
    height_cm FLOAT
);

CREATE TABLE IF NOT EXISTS logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    log_date DATE,
    activity_type VARCHAR(20),
    exercise_name VARCHAR(50),
    duration_minutes FLOAT,
    heart_rate FLOAT,
    weight_used_kg FLOAT,
    num_sets INT,
    reps INT,
    calories_burnt FLOAT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Weekly totals for a given user
-- SELECT YEARWEEK(log_date) AS week, SUM(calories_burnt) AS total_calories
-- FROM logs WHERE user_id = ? GROUP BY YEARWEEK(log_date);

-- Monthly totals for a given user
-- SELECT DATE_FORMAT(log_date, '%Y-%m') AS month, SUM(calories_burnt) AS total_calories
-- FROM logs WHERE user_id = ? GROUP BY DATE_FORMAT(log_date, '%Y-%m');

-- Yearly totals for a given user
-- SELECT YEAR(log_date) AS year, SUM(calories_burnt) AS total_calories
-- FROM logs WHERE user_id = ? GROUP BY YEAR(log_date);