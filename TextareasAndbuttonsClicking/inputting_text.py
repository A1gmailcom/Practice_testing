import time
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--disable-extensions")
options.add_argument("--disable-notifications")
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
driver.get("https://omayo.blogspot.com/")

# textArea = driver.find_element(By.ID, "ta1")
# textArea.send_keys("sankar")
# time.sleep(5)
# textArea.clear()


#so above is up to adding text into  the text area and remove it again


# checkboxEnabled = driver.find_element(By.ID,"checkbox1")
# checkboxEnabled.click()
# time.sleep(5)
# checkboxDisabled = driver.find_element(By.ID,"checkbox2")
# checkboxDisabled.click()
# time.sleep(5)
# So above are the chekboxes both in enabled and in disabled state

# radiobutton1 = driver.find_element(By.ID,"radio1")
# radiobutton1.click()
# time.sleep(5)
# radiobutton2 = driver.find_element(By.ID,"radio2")
# radiobutton2.click()
# time.sleep(5)
# So above are the radiobuttons both in enabled State

