-- Run this script to set up the database
CREATE DATABASE IF NOT EXISTS shoes_catalog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE shoes_catalog;

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    image_url VARCHAR(1024) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
