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

# Wait for menu button and click
menu_button = wait.until(
    EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
)
menu_button.click()
print("Hamburger menu clicked")

# Wait for logout link and click
logout_link = wait.until(
    EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
)

logout_link.click()

# Verify successful logout
wait.until(EC.visibility_of_element_located((By.ID, "login-button")))

print("Logout test passed!")

driver.quit()
