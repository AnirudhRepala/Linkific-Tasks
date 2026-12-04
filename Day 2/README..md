# README – MANUAL TESTING PROJECT
## Login and Registration Modules

**Project Type:** Manual Software Testing

**Modules Covered:** Login and Registration

**Prepared By:** ________________________________

**Date:** ________________________________

---

## 1. Project Overview

This project focuses on manual testing of the Login and Registration modules of a sample web application.

The objective is to identify functional issues, validate input fields, verify application behaviour, and ensure that the application works according to the defined requirements.

The project includes test case preparation, test scenario documentation, and requirements traceability.

## 2. Project Objectives

- Understand the functionality of Login and Registration modules.
- Identify positive and negative test scenarios.
- Prepare detailed test cases with clear steps and expected results.
- Validate mandatory fields and input restrictions.
- Verify error handling and security-related behaviour.
- Maintain traceability between requirements, test scenarios, and test cases.
- Organise testing documentation in a structured format.

## 3. Project Deliverables

The following documents have been prepared as part of this project:

| Deliverable | Description |
|---|---|
| Login Test Cases | 50 test cases covering login functionality and validation |
| Registration Test Cases | 30 test cases covering registration functionality and validation |
| Test Scenario Document | High-level test scenarios for both modules |
| Requirements Traceability Matrix (RTM) | Mapping of requirements to test scenarios and test cases |
| README | Project overview and test case writing guidelines |

## 4. Test Case Writing Guidelines

Test cases should be written in a clear, structured, and understandable format so that any tester can execute them without confusion.

### 4.1 Test Case Identification

Every test case should have a unique ID.

Examples:

- TC_LOGIN_001
- TC_LOGIN_002
- TC_REG_001
- TC_REG_002

The ID should help identify the module and the individual test case.

### 4.2 Test Scenario

A test scenario describes the functionality or condition that needs to be tested.

Example:

Verify login with valid credentials.

### 4.3 Preconditions

Preconditions describe the conditions that must be satisfied before executing a test case.

Example:

A registered and active user account must exist.

### 4.4 Test Steps

Test steps should provide clear, sequential instructions for executing the test case.

Example:

1. Open the application.
2. Navigate to the Login page.
3. Enter a valid username.
4. Enter a valid password.
5. Click the Login button.

### 4.5 Test Data

Test data contains the input values required to execute a test case.

Example:

- Username: valid registered email address
- Password: valid account password

Use appropriate test accounts and avoid including real users' passwords or sensitive information in test documentation.

### 4.6 Expected Result

The expected result describes the behaviour that should occur when the test steps are executed successfully.

Example:

The user should be authenticated and redirected to the dashboard.

### 4.7 Actual Result

The actual result records the behaviour observed during test execution.

It should be filled in only after executing the test case.

### 4.8 Status

The status indicates the outcome of test execution.

Common statuses include:

- Pass – Actual result matches the expected result.
- Fail – Actual result differs from the expected result.
- Blocked – Test execution cannot proceed due to a dependency or issue.
- Not Executed – Test case has not yet been executed.
- Not Applicable – The test case does not apply to the application's functionality.

## 5. Best Practices for Writing Test Cases

1. Write clear and simple test steps.
2. Keep each test case focused on a specific objective.
3. Avoid combining multiple unrelated validations in one test case.
4. Include both positive and negative test cases.
5. Cover boundary conditions and invalid inputs.
6. Verify mandatory fields and validation messages.
7. Ensure expected results are specific and measurable.
8. Avoid duplicate test cases.
9. Use meaningful and reusable test data.
10. Update test case status only after execution.
11. Maintain unique test case IDs.
12. Link test cases to their corresponding requirements whenever possible.

## 6. Types of Testing Covered

The project includes examples of the following testing areas:

- Functional Testing
- Positive Testing
- Negative Testing
- Field Validation Testing
- UI Testing
- Usability Testing
- Security-related Testing
- Error Handling Testing
- Boundary Value Testing
- Compatibility Testing

The actual applicability of each test depends on the application's supported features and requirements.

## 7. Test Case Execution Guidelines

Before executing test cases:

1. Understand the functionality of the module.
2. Review the test case and its preconditions.
3. Prepare the required test data.
4. Follow the test steps in the specified order.
5. Compare the actual behaviour with the expected result.
6. Record the actual result.
7. Update the execution status.
8. Report defects for failed test cases with clear reproduction steps and supporting evidence.

**Important:** Test cases prepared in this project are documentation deliverables. Their execution status should remain Not Executed until the corresponding tests have actually been performed.

## 8. Defect Reporting Guidelines

When an issue is identified during testing, it should be documented with the following details:

- Defect ID
- Defect Summary
- Module Name
- Steps to Reproduce
- Expected Result
- Actual Result
- Severity
- Priority
- Screenshot or Supporting Evidence
- Defect Status

A defect report should contain enough information for the development team to reproduce and investigate the issue.

## 9. Tools Used

| Tool | Purpose |
|---|---|
| Google Sheets | Test case documentation and tracking |
| Google Docs | Test scenario and RTM documentation |
| Web Browser | Application access and manual testing |
| GitHub (if used) | Project documentation and version control |

## 10. Conclusion

This project demonstrates the preparation and organisation of manual testing documentation for Login and Registration modules.

It provides practical exposure to writing test cases, identifying test scenarios, maintaining requirement traceability, and following standard test documentation practices.

The documentation can be extended with actual test execution results, defect reports, and additional testing modules as the project progresses.

---

**End of README**
