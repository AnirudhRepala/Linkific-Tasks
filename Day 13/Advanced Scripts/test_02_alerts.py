from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")

    wait = WebDriverWait(driver, 10)

    # 1. Accept a JavaScript alert
    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()

    alert = wait.until(EC.alert_is_present())
    print("Alert message:", alert.text)
    alert.accept()

    print("JS Alert accepted successfully!")

    # 2. Dismiss a JavaScript confirmation
    driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

    alert = wait.until(EC.alert_is_present())
    alert.dismiss()

    print("JS Confirm dismissed successfully!")

    # 3. Enter text into a JavaScript prompt
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()

    alert = wait.until(EC.alert_is_present())
    alert.send_keys("Hello Selenium")
    alert.accept()

    result = driver.find_element(By.ID, "result")
    assert "Hello Selenium" in result.text

    print("JS Prompt handled successfully!")

finally:
    driver.quit()
