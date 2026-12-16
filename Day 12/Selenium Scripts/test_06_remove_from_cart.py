from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

# Open SauceDemo
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Wait for Products page
wait.until(EC.url_contains("inventory"))

# Add product to cart
add_button = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack")
    )
)
add_button.click()

# Verify cart badge displays 1
wait.until(
    EC.text_to_be_present_in_element(
        (By.CLASS_NAME, "shopping_cart_badge"), "1"
    )
)

# Remove product from cart
remove_button = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "remove-sauce-labs-backpack")
    )
)
remove_button.click()

# Verify cart badge disappears
wait.until(
    EC.invisibility_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")
    )
)

print("Remove from cart test passed!")

# Close browser
driver.quit()
