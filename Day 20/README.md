
# ETL Testing Approach – Day 20

## 1. Introduction
ETL stands for Extract, Transform and Load. ETL testing verifies that data is correctly extracted from source systems, transformed according to business rules and loaded into target systems without data loss or corruption.

## 2. Objectives
- Validate source-to-target data accuracy.
- Verify transformation rules.
- Identify missing and duplicate records.
- Validate data completeness and consistency.
- Detect invalid data values.

## 3. ETL Testing Workflow

### Extract
Verify that the required data is correctly extracted from the source.

### Transform
Validate data transformations such as:
- Uppercase conversion using `UPPER()`
- Removing spaces using `TRIM()`
- Handling NULL values using `COALESCE()`
- Salary calculations and rounding using `ROUND()`
- Conditional transformations using `CASE`

### Load
Verify that transformed records are correctly loaded into the target system.

## 4. Testing Activities
- Source-to-target record count comparison.
- Aggregate validation using `SUM()` and `AVG()`.
- Missing and extra record identification.
- Data type validation.
- NULL value checks.
- Duplicate record checks.
- Transformation validation.
- Data quality validation.

## 5. Tools Used
- MySQL Workbench
- SQL
- Git and GitHub

## 6. Practical Implementation
A sample ETL testing environment was created using MySQL.

Activities performed:
1. Created source and target customer tables.
2. Inserted sample customer records.
3. Compared source and target record counts.
4. Validated salary totals and averages.
5. Checked missing records and data discrepancies.
6. Executed transformation test cases.
7. Performed data quality validation.

## 7. Key Findings
- Source and target record counts matched.
- Aggregate values matched.
- Transformation queries produced expected outputs.
- NULL city and unwanted spaces in a customer name were identified.
- No duplicate customer IDs or invalid salary values were detected.

## 8. Conclusion
ETL testing helps ensure data accuracy, completeness and consistency throughout the data integration process. SQL-based validation is useful for identifying issues during extraction, transformation and loading.
