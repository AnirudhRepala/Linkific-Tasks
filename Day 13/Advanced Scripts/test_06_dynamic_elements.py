from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # Click the Start button
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    # Wait for the dynamic element to become visible
    wait = WebDriverWait(driver, 10)
    result = wait.until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    # Verify the displayed text
    assert result.text == "Hello World!"

    print("Dynamic element loaded successfully!")
    print("Displayed text:", result.text)

finally:
    driver.quit()
