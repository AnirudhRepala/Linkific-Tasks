from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://automationexercise.com/")

# Click Signup / Login link
driver.find_element(By.LINK_TEXT, "Signup / Login").click()

# Verify login page
assert "Login to your account" in driver.page_source

print("Link test passed!")

driver.quit()