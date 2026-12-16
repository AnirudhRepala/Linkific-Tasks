# Day 12 – Selenium WebDriver Basics

## Overview

This project contains 13 beginner-level automation scripts created using Python and Selenium WebDriver

The scripts demonstrate basic browser automation and interaction with common web elements

## Tools and Technologies

- Python 3
- Selenium WebDriver
- Google Chrome
- Visual Studio Code

## Test Scripts

1. **Valid Login** – Automates login using valid credentials
2. **Invalid Login** – Tests login with incorrect credentials
3. **Empty Login** – Checks login behavior with empty fields
4. **Logout** – Automates the logout process
5. **Add to Cart** – Adds a product to the shopping cart and verifies the cart badge
6. **Remove from Cart** – Removes a product and checks that the cart badge disappears
7. **Product Search** – Opens the products page and performs a basic search-related check
8. **Dropdown** – Selects an option from a dropdown
9. **Checkbox** – Selects a checkbox and verifies its selection
10. **Radio Button** – Selects the Yes radio button and verifies the result
11. **Registration** - Opens up the signup page and attempts to submit the registration form
12. **Links** - Clicks the Signup / Login link and verifies the login page appears
13. **Images** - Finds the first product image and verifies that it is displayed on webpage

## Locators Used
The Selenium scripts demonstrate the following locator strategies:

1. **ID** – Used to locate elements by their ID
2. **NAME** – Used to locate elements by their name attribute
3. **CLASS_NAME** – Used to locate elements by class name
4. **TAG_NAME** – Used to locate elements by HTML tag
5. **LINK_TEXT** – Used to locate links by their visible text
6. **PARTIAL_LINK_TEXT** – Used to locate links using partial visible text
7. **CSS_SELECTOR** – Used to locate elements using CSS selectors
8. **XPATH** – Used to locate elements using XPath expressions

These locators were practiced through login, registration, search, dropdown, checkbox, radio button, link and image interactions

## Execution

Run each Python script separately from the terminal:

```
python3 test_01_valid_login.py
```

Replace the filename to execute another script.

## Execution Results

All 13 scripts were executed individually during practice, 11 passed while 2(Logout and Registration) did not pass the verification.

## Learning Outcomes

- Launching and closing browsers using Selenium
- Locating web elements using different locators
- Performing clicks and entering text
- Working with dropdowns, checkboxes and radio buttons
- Using basic assertions to verify test results
- Running Python automation scripts from the terminal

## Conclusion

This exercise provided practical experience with Selenium WebDriver basics and helped build an understanding of automating common web application interactions.
