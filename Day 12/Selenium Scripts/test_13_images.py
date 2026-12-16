from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://automationexercise.com/")

# Find first product image
image = driver.find_element(By.CSS_SELECTOR, ".product-image-wrapper img")

# Verify image is displayed
assert image.is_displayed()

print("Image test passed!")

driver.quit()