from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/iframe")

    # Switch to the iframe
    iframe = driver.find_element(By.ID, "mce_0_ifr")
    driver.switch_to.frame(iframe)

    # Locate and focus the editor
    editor = driver.find_element(By.ID, "tinymce")
    editor.click()

    # Select existing text and enter new text
    editor.send_keys(Keys.COMMAND, "a")
    editor.send_keys("Hello from Selenium!")

    # Verify the entered text
    actual_text = editor.get_attribute("textContent")
    print("Text inside iframe:", repr(actual_text))

    assert "Hello from Selenium!" in actual_text

    print("Iframe interaction successful!")

    # Switch back to the main page
    driver.switch_to.default_content()

    heading = driver.find_element(By.TAG_NAME, "h3")
    print("Main page heading:", heading.text)

finally:
    driver.quit()
