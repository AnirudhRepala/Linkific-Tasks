# Database Testing Guide

## Introduction

Database testing is the process of verifying the accuracy, consistency, integrity and reliability of data stored in a database.

It ensures that database operations work correctly and that data is stored and retrieved as expected.

## Testing Environment

- Database: MySQL
- Database Management Tool: MySQL Workbench
- Database Name: startersql
- Tables: users and addresses

## Database Testing Fundamentals

The following database testing concepts were covered:

- Data Integrity Testing: Verifying the accuracy and consistency of stored data.
- CRUD Testing: Testing Create, Read, Update and Delete operations.
- Constraint Testing: Validating PRIMARY KEY, FOREIGN KEY, UNIQUE and NOT NULL constraints.
- Data Validation: Checking data types, NULL values and duplicate records.
- Referential Integrity: Ensuring relationships between related tables remain valid.

## SQL Queries for Database Validation

The following SQL operations were practised:

- SELECT and WHERE for retrieving and filtering records.
- JOIN for validating relationships between tables.
- COUNT, SUM, AVG, MIN and MAX for aggregate calculations.
- GROUP BY and HAVING for grouped data validation.
- Subqueries for advanced validation.
- Duplicate and NULL value checks.

A total of 44 SQL validation queries were prepared.

## Data Integrity Testing

The following integrity checks were prepared and practised:

- Duplicate email validation.
- Primary key uniqueness validation.
- NULL value validation.
- Orphan record detection.
- Foreign key relationship validation.
- Negative salary validation.
- Data consistency checks.

## Test Data Creation

A separate test table named `test_users` was created to practise test data creation without modifying the original database tables.

The following scenarios were covered:

- Inserting valid test records.
- Testing boundary salary values.
- Inserting NULL values in nullable columns.
- Testing duplicate email constraints.
- Testing NOT NULL constraints.
- Verifying inserted test data.
- Cleaning up temporary test data.

The temporary test table was removed after testing.

## Tools and Technologies Used

- MySQL
- MySQL Workbench
- SQL
- Google Docs for test documentation
- Git and GitHub for version control

## Conclusion

Database testing practice was completed using MySQL Workbench. SQL queries and test scripts were prepared and used to validate database records, relationships, constraints and data integrity.

The activity provided practical experience in SQL-based database validation and test data management.
