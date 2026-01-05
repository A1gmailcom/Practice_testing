from selenium import webdriver
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v141.page import navigate

options = webdriver.ChromeOptions()
options.add_argument("start-maximized")
options.add_argument("disable-infobars")
options.add_argument("disable-extensions")
driver = webdriver.Chrome(options=options)
driver.get("https://omayo.blogspot.com/")

#naviagting to Urls anchor links

# driver.find_element(By.ID,"selenium143").click()
# driver.refresh()
# time.sleep(2)

#navigating to page and navigating back and forwsrd again

# driver.find_element(By.XPATH,"//a[text()='Page One']").click()
# driver.back()
# time.sleep(2)
# driver.find_element(By.XPATH,"//input[@name='q']").send_keys('sankar')
# driver.refresh()
# time.sleep(2)
# driver.forward()
# time.sleep(2)
# driver.quit()