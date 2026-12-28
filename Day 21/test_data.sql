CREATE DATABASE IF NOT EXISTS day21_test_data;

USE day21_test_data;

-- Users table
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL
);

-- Products table
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

-- Orders table
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    user_id INT,
    product_id INT,
    quantity INT,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Sample user data
INSERT INTO users VALUES
(1, 'Rahul Sharma', 'rahul@example.com'),
(2, 'Priya Kumar', 'priya@example.com'),
(3, 'Arjun Reddy', 'arjun@example.com');

-- Sample product data
INSERT INTO products VALUES
(101, 'Laptop', 55000.00),
(102, 'Mobile Phone', 25000.00),
(103, 'Headphones', 2500.00);

-- Sample order data
INSERT INTO orders VALUES
(1001, 1, 101, 1),
(1002, 2, 102, 2),
(1003, 3, 103, 1);