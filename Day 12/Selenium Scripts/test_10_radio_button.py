from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# Open practice page
driver.get("https://demoqa.com/radio-button")

# Select Yes radio button
radio = driver.find_element(By.XPATH, "//label[@for='yesRadio']")
radio.click()

# Verify selection
result = driver.find_element(By.CLASS_NAME, "text-success")
assert result.text == "Yes"

print("Radio button test passed!")

driver.quit()
