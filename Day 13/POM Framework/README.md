Day 13 – Page Object Model (POM) Framework

Project Overview

This project demonstrates the Page Object Model (POM) design pattern using Python, Selenium WebDriver and Pytest.

The framework separates page elements and actions from test cases, making the automation code easier to maintain and reuse.

Technologies Used

 Python
 Selenium WebDriver
 Pytest
 Visual Studio Code
 Google Chrome

 Project Structure

POM Framework/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   └── home_page.py
│
├── tests/
│   └── test_login.py
│
└── conftest.py

Framework Components

Login Page

Contains login-page locators and reusable methods for entering usernames, passwords, and clicking the login button.

Home Page

Contains the page title locator and a method to retrieve the inventory page title.

conftest.py

Uses a Pytest fixture to initialize the Chrome browser, maximize the window, provide the browser instance to tests, and close it after execution.

Test Login

Contains the valid-login test case. It uses the LoginPage and HomePage classes to perform and verify login functionality.

Test Scenario

Valid Login

Open the SauceDemo application.
Enter valid login credentials.
Click the Login button.
Verify that the inventory page displays the title "Products".

Test Execution

Run the following command from the POM Framework directory:


python3 -m pytest -v


Execution Result

- Total test cases: 1
- Passed: 1
- Failed: 0

The valid login test was successfully executed using the POM framework.

Conclusion

The project demonstrates how the Page Object Model separates test logic from page-specific actions and locators. Pytest fixtures provide reusable browser setup and teardown, while Selenium WebDriver performs browser automation.