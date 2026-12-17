# Day 13 – Advanced Selenium & Automation Frameworks

## Project Overview

This project demonstrates advanced Selenium automation concepts and automation framework development using Python, Pytest, Java and TestNG.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Java JDK
- TestNG
- Maven
- Visual Studio Code

## Deliverable 1: Advanced Selenium Scripts

Created and executed six Python Selenium scripts covering:

1. Explicit Waits
2. JavaScript Alerts
3. Frames and iFrames
4. Multiple Windows
5. Mouse Hover using ActionChains
6. Dynamic Elements

All six scripts were executed successfully.

## Deliverable 2: Page Object Model 

Implemented a basic POM framework using Python, Selenium and Pytest.

Components:
- `login_page.py` – Login page locators and actions.
- `home_page.py` – Home page title verification.
- `conftest.py` – Browser setup and teardown fixture.
- `test_login.py` – Valid login test.

Execution result:  test passed

## Deliverable 3: TestNG Test Suite (Java)

Created a Maven-based Java project with Selenium and TestNG dependencies.

Components:
- `LoginTest.java` – TestNG login test.
- `testng.xml` – Test suite configuration.
- `pom.xml` – Project dependencies and Maven configuration.

The TestNG suite was executed successfully using Maven.

Execution result:
- Tests run: 1
- Failures: 0
- Errors: 0
- Skipped: 0

## Deliverable 4: Automation Framework

Created a basic Java Selenium and TestNG framework with the following components:

- `BaseTest.java` – Browser initialization and teardown.
- `LoginPage.java` – Login page locators and reusable methods.
- `LoginTest.java` – Login automation test.
- `testng.xml` – Test suite execution configuration.

The framework uses Page Object Model to separate page-specific actions from test logic.

## Deliverable 5: Documentation

This README documents the project structure, technologies, implemented automation concepts, and execution results.

## Conclusion

The assignment provided practical exposure to advanced Selenium operations, Page Object Model, Pytest fixtures, TestNG annotations, Maven dependencies and automation framework organization.
