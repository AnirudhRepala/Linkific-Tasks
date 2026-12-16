from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

# Leave username and password empty

# Click login button
driver.find_element(By.ID, "login-button").click()

# Verify validation error
error_message = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text

assert "Username is required" in error_message

print("Empty login test passed!")

# Close browser
driver.quit()
