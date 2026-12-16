from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

# Open dropdown practice page
driver.get("https://the-internet.herokuapp.com/dropdown")

# Select option 1
dropdown = Select(driver.find_element(By.ID, "dropdown"))
dropdown.select_by_value("1")

# Verify selection
assert dropdown.first_selected_option.text == "Option 1"

print("Dropdown test passed!")

driver.quit()
