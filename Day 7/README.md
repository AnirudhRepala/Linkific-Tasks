# Day 7 – System Testing and Integration Testing

## Overview

This project focuses on understanding and documenting System Testing and Integration Testing using an e-commerce application as an example.

The objective is to verify that the complete application works correctly and that different modules communicate and exchange data as expected.

## System Testing

System Testing is the process of testing the complete, integrated application to verify that it meets the specified requirements.

It checks the application's overall functionality and behavior.

### Types of System Testing

- **Functional Testing:** Verifies features such as login, search, cart and checkout.
- **Performance Testing:** Checks application speed, response time and stability.
- **Security Testing:** Checks authentication, authorization and data protection.
- **Usability Testing:** Verifies whether the application is easy to use.
- **Compatibility Testing:** Checks application behavior across different browsers, devices and operating systems.

### System Testing Approach

1. Understand the application requirements.
2. Identify the application's major features.
3. Prepare system test scenarios and test cases.
4. Execute tests in a suitable test environment.
5. Compare actual results with expected results.
6. Report defects and record test execution status.

##  Integration Testing

Integration Testing verifies whether two or more modules work together correctly.

It focuses on communication, data exchange and interactions between connected modules.

### Integration Testing Approaches

- **Big Bang Integration:** All modules are integrated together and tested as a complete system.
- **Top-Down Integration:** Testing starts with higher-level modules, while lower-level modules may initially be replaced with stubs.
- **Bottom-Up Integration:** Testing starts with lower-level modules, using drivers when required.
- **Sandwich Integration:** Combines Top-Down and Bottom-Up approaches.

### Example Integration Scenarios

- Login module communicating with the user dashboard.
- Search module displaying results from the product catalog.
- Cart module communicating with the checkout module.
- Payment module communicating with the order module.
- API requests exchanging data with the application.

## API Testing Using Postman

API testing verifies whether application programming interfaces work correctly.

Postman was used to understand and prepare API requests.

The practice covered:

- GET – Retrieve data.
- POST – Create data.
- PUT – Update an existing resource.
- PATCH – Partially update a resource.
- DELETE – Delete a resource.
- HTTP status code validation.
- JSON response validation.
- Request and response verification.

JSONPlaceholder was used as a sample REST API for preparing and understanding API requests.

## Integration Test Cases

Test cases were prepared across the following areas:

- Login and Dashboard Integration.
- Search and Search Results Integration.
- Cart and Payment Integration.
- Form and Database Integration.
- API Request and Response Integration.
- Data Flow and Error Handling.

These scenarios cover communication between modules, data exchange, validation and error handling.

## Test Execution and Results

Test cases were organized in a spreadsheet to record their execution details.

The following statuses were used:

- **Pass:** Actual result matches the expected result.
- **Fail:** Actual result does not match the expected result.
- **Blocked:** Testing cannot proceed because a required dependency, environment, or access is unavailable.
- **Not Executed:** The test case has not been attempted.

Some database-level and backend integration scenarios require access to internal systems that are not available in the current demo environment. Such cases are documented with the appropriate execution status and reason.

## Tools Used

- Postman – API testing.
- JSONPlaceholder – Sample REST API.
- Git and GitHub – Version control and project documentation.
- Google Sheets / Microsoft Excel – Test case management and execution tracking.

## Conclusion

Through this assignment, I learned the differences between System Testing and Integration Testing, their approaches and how modules interact within an application.

I also gained an understanding of API testing using Postman, HTTP methods, status codes, JSON responses and integration test case preparation.

This exercise helped me understand how QA engineers verify complete application behavior and interactions between different components.
