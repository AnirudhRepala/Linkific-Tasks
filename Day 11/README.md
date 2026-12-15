# Test Automation Basics

## Introduction

Test automation is the process of using tools, frameworks and scripts to execute software test cases automatically and compare actual results with expected results.

It helps reduce repetitive manual effort, improve test execution efficiency and support regression testing.

## Objectives of Test Automation

- Reduce repetitive manual testing
- Improve test execution speed
- Increase test coverage
- Identify defects earlier
- Improve consistency and reliability
- Support continuous integration and delivery
- Make regression testing more efficient

## Automation vs Manual Testing

### Manual Testing

Manual testing involves executing test cases manually without using automation scripts.

Examples:
- Exploratory testing
- Usability testing
- Visual inspection
- Testing new or frequently changing features

### Automation Testing

Automation testing uses tools and scripts to execute predefined test cases.

Examples:
- Repeated login validation
- Regression testing
- Data-driven testing
- Cross-browser testing
- API response validation

Both approaches are important and complement each other

## 4. Common Test Automation Tools

### Selenium WebDriver
Used for automating web applications across supported browsers.

### Cypress
Used for frontend and end-to-end web application testing.

### Playwright
Used for cross-browser web automation and end-to-end testing.

### Appium
Used for automating native, hybrid, and mobile web applications.

### Postman
Used for API testing, request validation, and automated API test scripts.

### REST Assured
A Java library used for REST API automation.

### PyTest
A Python testing framework used to organize and execute test cases.

### JUnit and TestNG
Java testing frameworks used to organize and execute automated tests.

## Types of Automation Frameworks

### Linear Framework
Test scripts are written sequentially, with actions and test data generally included in the same script.

### Modular Framework
The application is divided into smaller modules and reusable functions are created for each module.

### Data-Driven Framework
Test scripts use external data sources to execute the same test with multiple input values.

### Keyword-Driven Framework
Test actions are represented by keywords, allowing test execution to be organized around reusable operations.

### Hybrid Framework
Combines multiple framework approaches to improve flexibility and maintainability.

### Page Object Model (POM)
A design pattern that separates page-specific locators and actions from test scripts.

## Basic Selenium Automation Workflow

A typical Selenium automation script follows these steps:

1. Import Selenium WebDriver
2. Launch the browser
3. Open the application URL
4. Locate web elements
5. Perform actions such as clicking and entering text
6. Validate the application behavior using assertions
7. Close the browser

Example:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

assert "inventory" in driver.current_url

print("Login test passed!")

driver.quit()
```

**Explanation:**
- `webdriver.Chrome()` launches Chrome.
- `driver.get()` opens the application.
- `find_element()` locates an element.
- `send_keys()` enters text.
- `click()` performs a click action.
- `assert` validates the expected condition.
- `quit()` closes the browser session.

## Benefits of Test Automation

- Faster execution of repetitive test cases
- Improved consistency
- Reusable test scripts
- Better regression test coverage
- Reduced manual effort over repeated test cycles
- Integration with CI/CD pipelines
- Faster feedback on application changes

## Challenges of Test Automation

- Initial development and setup effort
- Programming knowledge requirements
- Script maintenance when application elements change
- Unstable or flaky test scripts
- Test environment and test data dependencies
- Tool licensing and infrastructure costs

## Best Practices

- Automate stable and repetitive test cases first
- Select test cases based on business value and execution frequency
- Use meaningful test names
- Follow a structured framework such as POM
- Avoid hard-coded test data wherever practical
- Use appropriate waits instead of unnecessary fixed delays
- Maintain reusable functions and methods
- Use assertions to validate expected results
- Store source code in Git and GitHub
- Review failed tests before reporting defects
- Maintain automation scripts when application functionality changes

## Conclusion

Test automation improves software testing efficiency by reducing repetitive work and supporting consistent test execution

Tools such as Selenium, Python, PyTest, Postman and Jenkins can be combined to build and maintain automation solutions

A successful automation approach requires proper test case selection, framework design, execution, reporting and regular maintenance. Manual testing remains essential for exploratory testing and scenarios requiring human judgment.
