from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

    # Locate and click the Start button
    start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
    start_button.click()

    # Wait until the hidden result becomes visible
    wait = WebDriverWait(driver, 10)

    result = wait.until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    # Verify the result
    assert result.text == "Hello World!"

    print("Explicit wait test passed!")

finally:
    driver.quit()
