from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/hovers")

    # Locate the first profile image
    image = driver.find_element(By.XPATH, "(//div[@class='figure'])[1]")

    # Perform mouse hover
    actions = ActionChains(driver)
    actions.move_to_element(image).perform()

    # Verify hover text appears
    name = driver.find_element(By.XPATH, "(//div[@class='figcaption']/h5)[1]")

    assert name.is_displayed()

    print("Mouse hover performed successfully!")
    print("Displayed text:", name.text)

finally:
    driver.quit()
