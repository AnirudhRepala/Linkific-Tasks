from selenium import webdriver
from selenium.webdriver.common.by import By

# Initialize Chrome browser
driver = webdriver.Chrome()

# Open SauceDemo website
driver.get("https://www.saucedemo.com/")

# Maximize browser window
driver.maximize_window()

# Enter valid username
driver.find_element(By.ID, "user-name").send_keys("standard_user")

# Enter valid password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Click login button
driver.find_element(By.ID, "login-button").click()

# Verify successful login
assert "inventory" in driver.current_url

print("Valid login test passed!")

# Close browser session
driver.quit()
