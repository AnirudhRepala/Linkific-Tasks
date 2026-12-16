from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Wait for inventory page
wait.until(EC.url_contains("inventory"))

# Add first product to cart
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

# Verify cart badge
cart_badge = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
)

assert cart_badge.text == "1"

print("Add to cart test passed!")

driver.quit()
