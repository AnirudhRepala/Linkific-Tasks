from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open Products page directly
driver.get("https://automationexercise.com/products")

# Search for a product
search_box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "search_product"))
)
search_box.send_keys("Top")

# Click search button
driver.find_element(By.ID, "submit_search").click()

# Verify search results
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "features_items"))
)

assert "Searched Products" in driver.page_source

print("Product search test passed!")

# Close browser
driver.quit()
