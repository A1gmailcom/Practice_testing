import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://letcode.in/frame")
driver.maximize_window()

#parent and child nested Frames

# first_frame = driver.find_element(By.XPATH,"//iframe[@id='firstFr']")
# driver.switch_to.frame(first_frame)
# first_name = driver.find_element(By.XPATH,"//input[@name='fname']")
# first_name.send_keys("Sankar")
# last_name = driver.find_element(By.XPATH,"//input[@name='lname']")
# last_name.send_keys("Narayana")
# time.sleep(2)
# Second_frame = driver.find_element(By.XPATH,"//iframe[@src='innerframe']")
# driver.switch_to.frame(Second_frame)
# driver.find_element(By.NAME,"email").send_keys("sankar@gmail.com")
# driver.switch_to.parent_frame()
# driver.find_element(By.NAME,"fname").clear()
# driver.find_element(By.NAME,"lname").clear()
# driver.switch_to.default_content()
# page_heading = driver.find_element(By.XPATH,"//div[@class='container']//h1[text()='Frame']")
# print(page_heading.text)
# time.sleep(2)

#Sibling Frames and Parent and Child Frame (Go TO : https://the-internet.herokuapp.com/nested-frames")


