
# Day 21 – Test Data Management and Synthetic Data

## Introduction

Test Data Management (TDM) is the process of creating, organizing, maintaining and managing test data required for software testing.

It ensures that testers have suitable data to validate application functionality without exposing real customer information.

## Objectives

- Generate realistic test data using Python Faker
- Create reusable synthetic datasets
- Protect sensitive information through data masking
- Generate different categories of test data
- Organize test data in CSV, JSON and SQL formats
- Generate large datasets for testing purposes

## 3. Test Data Generation

Python Faker was used to generate realistic synthetic customer information

The customer dataset contains:
- Customer ID
- Name
- Email
- City
- Phone number

**Script:** `generate_test_data.py`

**Output:** `synthetic_customers.csv`

The script successfully generated 10 synthetic customer records

## 4. Synthetic Dataset Creation

Additional datasets were generated for users, products and orders

| Dataset | Records | Purpose |
|---|---:|---|
| Users | 10 | User-related testing |
| Products | 10 | Product and price validation |
| Orders | 20 | Order-related testing |

**Generated files:**
- `synthetic_users.csv`
- `synthetic_products.csv`
- `synthetic_orders.csv`

**Script:** `generate_datasets.py`

## 5. Data Masking

Data masking hides sensitive information while preserving a usable data format

Examples implemented:

- Name masking: `Anirudh` → `A******`
- Email masking: `anirudh@example.com` → `a******@example.com`
- Phone masking: `9876543210` → `******3210`

**Script:** `data_masking.py`

## 6. Test Data Categories

Different categories of test data were created to represent common testing scenarios

- **Valid data:** Contains acceptable input values
- **Invalid data:** Contains incorrect or unacceptable input values
- **Boundary data:** Tests minimum and maximum input values
- **Edge-case data:** Includes unusual values such as whitespace and NULL
- **Duplicate data:** Represents repeated records

**Script:** `test_data_categories.py`

## 7. Large Synthetic Dataset Generation

A larger customer dataset was generated to demonstrate test data generation at scale

- Generated 10,000 synthetic customer records
- Stored the generated records in CSV format
- Verified the record count using the terminal

**Script:** `generate_large_dataset.py`

**Output:** `large_synthetic_customers.csv`

## 8. Test Data Organization Structure

The Day 21 folder contains the following files:

### Python Scripts
- `generate_test_data.py`
- `generate_datasets.py`
- `data_masking.py`
- `test_data_categories.py`
- `generate_large_dataset.py`

### CSV Datasets
- `synthetic_customers.csv`
- `synthetic_users.csv`
- `synthetic_products.csv`
- `synthetic_orders.csv`
- `large_synthetic_customers.csv`

### JSON Dataset
- `synthetic_data.json`

### SQL Dataset
- `test_data.sql`

The JSON file contains representative sample records for users, products and orders

The SQL file provides sample table definitions, relationships and INSERT statements for users, products and orders. It is a prepared SQL seed-data example and was not executed as part of this exercise.

## 9. Tools and Technologies

- Python
- Faker library
- CSV module
- JSON format
- SQL
- Visual Studio Code
- Git and GitHub

## 10. Validation Results

- Successfully generated 10 synthetic customer records
- Successfully generated 10 users, 10 products and 20 orders
- Verified the generated CSV datasets
- Executed data masking functions for names, emails and phone numbers
- Generated and verified a large dataset containing 10,000 customer records
- Created and reviewed the test-data category examples
- Created a representative JSON dataset
- Prepared a SQL file containing sample table definitions and records
- Confirmed that the generated files were available in the project folder

## 11. Conclusion

This exercise demonstrated Test Data Management using Python Faker, synthetic dataset generation, data masking, test-data categorization and organization of data in CSV, JSON and SQL formats.

These practices help testers create, organize and reuse suitable test data while protecting sensitive information.






