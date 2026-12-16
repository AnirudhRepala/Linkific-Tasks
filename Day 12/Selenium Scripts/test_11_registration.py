from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

# Open website
driver.get("https://automationexercise.com/")

# Click Signup / Login
driver.find_element(By.LINK_TEXT, "Signup / Login").click()

# Enter name and email
driver.find_element(By.NAME, "name").send_keys("Test User")
driver.find_element(By.XPATH, "//input[@data-qa='signup-email']").send_keys("testuser98765@example.com")

# Click Signup
driver.find_element(By.XPATH, "//button[@data-qa='signup-button']").click()

# Verify registration form appears
assert "ENTER ACCOUNT INFORMATION" in driver.page_source.upper()

print("Registration form test passed!")

driver.quit()
