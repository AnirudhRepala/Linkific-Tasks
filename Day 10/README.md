# Test Management and Metrics Dashboard

## 1. Project Overview

This project demonstrates a basic test management process using Google Sheets. It covers test planning, test case organization, test execution tracking, execution reporting and monitoring testing metrics through a dashboard.

The project uses the SauceDemo application as the test environment for executing selected login test scenarios.

## 2. Tools and Technologies

- Google Sheets – Test management and execution tracking
- SauceDemo – Web application used for testing
- Google Sheets Charts – Test metrics visualization

## 3. Workbook Structure

The test management workbook contains the following sheets:

### Project Overview
Provides a summary of the testing project and its basic information.

### Test Suites
Organizes test cases into relevant testing suites.

### Test Case Repository
Contains test case details, including:
- Test Case ID
- Test Case Title
- Preconditions
- Test Steps
- Expected Result
- Priority
- Execution Status

### Test Runs
Maintains test run information, including the test run ID and execution details.

### Execution Results
Records the outcome of each test case execution.

The execution records include:
- Test Run ID
- Test Case ID
- Result
- Actual Result
- Defect ID (if failed)
- Execution Notes

### Testing Metrics Dashboard
Displays testing metrics using spreadsheet formulas and charts.

The dashboard tracks:
- Total Test Cases
- Passed Tests
- Failed Tests
- Blocked Tests
- Not Executed Tests
- Executed Tests
- Test Execution Rate
- Pass Rate
- Fail Rate
- Defects Linked
- Test Execution Status Distribution

## 4. Test Execution Approach

Test cases were selected from the test case repository and executed manually against the SauceDemo application.

The execution process involved:

1. Reviewing the test case and its preconditions.
2. Performing the defined test steps.
3. Comparing the actual result with the expected result.
4. Recording the execution status.
5. Documenting observations and execution notes.
6. Recording a defect ID when a confirmed defect is linked to a failed test.

The following execution statuses were used:

- **Passed:** Actual result matches the expected result.
- **Failed:** Actual result does not match the expected result.
- **Blocked:** Testing cannot be completed because of an external dependency or missing information.
- **Not Executed:** The test case has not yet been executed.

## 5. Test Execution Summary

A total of 10 test cases were included in the execution run.

Execution results:

- Total Test Cases: 10
- Passed: 8
- Failed: 1
- Blocked: 1
- Not Executed: 0

### Execution Metrics

- Test Execution Rate: 90%
- Pass Rate: 88.89%
- Fail Rate: 11.11%
- Defects Linked: 0

The execution rate represents the percentage of planned test cases executed

The pass rate and fail rate are calculated using the number of executed tests, excluding blocked and not-executed cases

## 6. Metrics Dashboard

The Testing Metrics Dashboard provides a visual representation of the execution results

A pie chart displays the distribution of passed, failed and blocked test cases

Scorecard charts display important metrics such as:
- Test Execution Rate
- Pass Rate
- Fail Rate
- Defects Linked
- Test Coverage
- Defect Removal Efficiency

The dashboard uses formulas linked to the Execution Results sheet. Therefore, when execution statuses are updated, the corresponding metrics and charts recalculate automatically

## 7. Metric Limitations

Some metrics are left blank or marked N/A because the required project information was not available.

These include:
- Requirement Coverage
- Defect Removal Efficiency
- Application Size (KLOC)
- Defect Density

These metrics require additional information such as a formal requirements list, confirmed defect records or source-code size.

No values were invented for unavailable metrics.

## 8. Key Learnings

Through this exercise, I learned:

- How to organize test cases into test suites.
- How to maintain a test case repository.
- How to create and track test runs.
- How to record actual execution results.
- How to distinguish Passed, Failed, Blocked and Not Executed statuses.
- How to calculate test execution rate, pass rate and fail rate.
- How to create charts and scorecards in Google Sheets.
- How to build a dashboard that updates automatically using spreadsheet formulas.
- How testing metrics help monitor testing progress and execution status.

## 9. Conclusion

This exercise provided practical experience with test management activities, from maintaining test cases to recording execution results and monitoring testing metrics.

The Google Sheets workbook demonstrates how test execution information can be organized and converted into a visual dashboard to support testing progress tracking and reporting.
