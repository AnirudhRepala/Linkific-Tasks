from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/windows")

    # Store the current window
    parent_window = driver.current_window_handle

    # Open a new window
    driver.find_element(By.LINK_TEXT, "Click Here").click()

    # Switch to the new window
    driver.switch_to.window(driver.window_handles[1])

    # Verify the new window
    heading = driver.find_element(By.TAG_NAME, "h3")
    assert heading.text == "New Window"

    print("New window opened successfully!")

    # Close new window and return to parent
    driver.close()
    driver.switch_to.window(parent_window)

    print("Returned to original window!")

finally:
    driver.quit()
