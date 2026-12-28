
# Day 21 – Test Data Management and Synthetic Data

## 1. Introduction
Test Data Management (TDM) is the process of creating, organizing, maintaining and managing test data required for software testing.

It ensures that testers have suitable data to validate application functionality without exposing real customer information.

## 2. Objectives
- Generate realistic test data.
- Create reusable synthetic datasets.
- Protect sensitive information through data masking.
- Organize test data for easy access and reuse.
- Support manual, API, database and automation testing.

## 3. Test Data Generation

Python Faker was used to generate realistic synthetic customer information.

The generated customer dataset contains:
- Customer ID
- Name
- Email
- City
- Phone number

**Script:** `generate_test_data.py`

**Output:** `synthetic_customers.csv`

## 4. Synthetic Dataset Creation

Three additional datasets were generated:

| Dataset | Records | Purpose |
|---|---:|---|
| Users | 10 | User-related testing |
| Products | 10 | Product and price validation |
| Orders | 20 | Order-related testing |

Generated files:
- `synthetic_users.csv`
- `synthetic_products.csv`
- `synthetic_orders.csv`

**Script:** `generate_datasets.py`

## 5. Data Masking

Data masking hides sensitive information while preserving a usable data format.

Examples implemented:
- Name masking: `Anirudh` → `A******`
- Email masking: `anirudh@example.com` → `a******@example.com`
- Phone masking: `9876543210` → `******3210`

**Script:** `data_masking.py`

## 6. Test Data Organization Structure

The Day 21 folder contains:

- `generate_test_data.py`
- `generate_datasets.py`
- `data_masking.py`
- `synthetic_customers.csv`
- `synthetic_users.csv`
- `synthetic_products.csv`
- `synthetic_orders.csv`
- `README.md`

Organization practices:
- Keep test data separate from application code.
- Use synthetic data instead of real customer data.
- Store reusable datasets in CSV format.
- Maintain separate scripts for generation and masking.
- Keep project files organized in GitHub.

## 7. Tools and Technologies
- Python
- Faker library
- CSV module
- Visual Studio Code
- Git and GitHub

## 8. Validation Results
- Successfully generated 10 synthetic customer records.
- Successfully generated 10 users, 10 products and 20 orders.
- Verified the generated CSV datasets.
- Executed data masking functions for names, emails and phone numbers.
- Confirmed that the generated files were available in the project folder.

## 9. Conclusion

Test Data Management helps testers create, organize and reuse suitable test data while protecting sensitive information.

This exercise demonstrated synthetic data generation using Python Faker, CSV dataset creation, basic data masking and test data organization.

