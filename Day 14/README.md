# API Testing & Postman Automation

## Overview

 I learned about API testing and automation using Postman and Newman CLI. It covers HTTP methods, CRUD operations, request validation, authentication, automated test scripts, environment variables and data-driven testing.

## Tools & Technologies

- Postman – API testing and collection management
- Newman CLI – Command-line collection execution
- JavaScript – Writing automated test scripts
- JSON – API request and response data
- CSV – Data-driven testing
- Git & GitHub – Version control

## Key Concepts Covered

### 1. HTTP Methods and CRUD Operations
- GET – Retrieve resources
- POST – Create resources
- PUT – Update resources
- PATCH – Partially update resources
- DELETE – Remove resources

### 2. Authentication
- Basic Authentication
- Bearer Token Authentication
- API Key Authentication
- Digest Authentication
- OAuth 2.0

### 3. Automated API Testing

Implemented Postman test scripts to validate:
- HTTP status codes
- Response body and JSON properties
- Response data
- Successful API operations
- Response validation using assertions

### 4. Environment Variables

Used environment variables to manage reusable values such as base URLs and authentication details.

### 5. Data-Driven Testing

Implemented data-driven testing using CSV files containing multiple test data records.

Created a collection to execute POST requests using different data sets through iterations.

### 6. Newman CLI Execution

Executed Postman collections from the command line using Newman.

Example:

newman run Day14_Newman_Collection.json \
-d DataFiles/day14_post_test_data.csv

Execution results:
- Iterations: 3
- Requests: 3
- Assertions: 9
- Failed requests: 0
- Failed assertions: 0

## How to Execute

1. Install Node.js.
2. Install Newman:

```
npm install -g newman
```

3. Navigate to the project directory.
4. Execute the collection using the Newman command shown above.
5. Review the execution summary in the terminal.

## Learning Outcomes

- Understanding REST API testing.
- Performing CRUD operations.
- Validating API responses using JavaScript assertions.
- Managing authentication and environment variables.
- Implementing data-driven testing.
- Executing Postman collections using Newman CLI.

## Conclusion

This project provided practical experience in manual and automated API testing, request and response validation, data-driven testing and command-line execution using Newman.
