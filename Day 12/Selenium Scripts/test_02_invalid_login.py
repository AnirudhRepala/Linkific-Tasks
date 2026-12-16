from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

# Enter valid username
driver.find_element(By.ID, "user-name").send_keys("standard_user")

# Enter invalid password
driver.find_element(By.ID, "password").send_keys("wrong_password")

# Click login button
driver.find_element(By.ID, "login-button").click()

# Verify error message
error_message = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text

assert "Username and password do not match" in error_message

print("Invalid login test passed!")

# Close browser
driver.quit()
