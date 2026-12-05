# Functional Test Cases – Login Module

## Project
E-commerce Website

## Module
User Login

## Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result | Priority |
|---|---|---|---|---|
| TC_LOGIN_001 | Login with valid credentials | Enter valid username and password; click Login | User should log in successfully | High |
| TC_LOGIN_002 | Login with invalid password | Enter valid username and incorrect password | Error message should be displayed | High |
| TC_LOGIN_003 | Login with invalid username | Enter invalid username and valid password | Login should fail with an error message | High |
| TC_LOGIN_004 | Login with empty fields | Leave username and password blank; click Login | Required field validation should appear | Medium |
| TC_LOGIN_005 | Login with empty password | Enter username and leave password blank | Password validation should appear | Medium |
| TC_LOGIN_006 | Password masking | Enter a password in the password field | Password characters should be masked | Low |
| TC_LOGIN_007 | Login with leading/trailing spaces | Enter credentials with unnecessary spaces | Application should handle spaces appropriately | Medium |

## Notes
- These are test cases for a e-commerce login module.

