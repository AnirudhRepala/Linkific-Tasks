from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# Open checkbox practice page
driver.get("https://the-internet.herokuapp.com/checkboxes")

# Select first checkbox
checkbox = driver.find_elements(By.XPATH, "//input[@type='checkbox']")[0]
checkbox.click()

# Verify checkbox is selected
assert checkbox.is_selected()

print("Checkbox test passed!")

driver.quit()
