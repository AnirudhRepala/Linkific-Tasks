# Test Project

## Project Overview
This repository contains software testing deliverables organized by testing type.

## Repository Structure

```text
test-project/
│
├── test-cases/
│   ├── functional/
│   ├── integration/
│   └── regression/
│
├── test-data/
│
├── bug-reports/
│
├── test-plans/
│
├── screenshots/
│
└── README.md
```

## Purpose
- Store functional, integration, and regression test cases.
- Maintain test data required for test execution.
- Document defects and their supporting screenshots.
- Maintain test plans and testing documentation.

## Test Approach

Testing will follow a structured manual testing approach.

- Review requirements and identify test scenarios.
- Prepare test cases with steps and expected results.
- Execute test cases using the selected test environment.
- Record actual results and identify defects.
- Retest fixed defects and perform regression testing.

## How to Run Tests

1. Open the relevant test case file in the `test-cases/` folder.
2. Review the test scenario and test steps.
3. Execute the steps manually in the application.
4. Compare actual results with expected results.
5. Record the test status as Pass or Fail.
6. Report any defects in the `bug-reports/` folder.

## Test Environment Setup

- Operating System: macOS
- Browser: Google Chrome
- Browser Developer Tools: Chrome DevTools
- Version Control: Git and GitHub
- Documentation Format: Markdown (`.md`)

## Test Data Setup

- Store test data in the `test-data/` folder.
- Use valid and invalid test data for different scenarios.
- Include positive, negative, and boundary test data where applicable.
- Avoid storing real passwords or sensitive personal information.

## Bug Reporting

Defects will be documented in the `bug-reports/` folder.

Each bug report should include:

- Bug ID
- Bug Title
- Environment
- Preconditions
- Steps to Reproduce
- Expected Result
- Actual Result
- Severity
- Priority
- Screenshot or supporting evidence
- Bug Status
