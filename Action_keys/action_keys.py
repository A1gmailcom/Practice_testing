import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(10)

#doubleclick
# doubleClick_button = driver.find_element(By.XPATH,"//button[text()=' Double click Here   ']")
# actions = ActionChains(driver)
# actions.double_click(doubleClick_button).perform()
# alert = driver.switch_to.alert
# print(alert.text)
# alert.accept()
# time.sleep(1)

#RightClick

# nav_link=driver.find_element(By.ID,"selenium143")
# actions = ActionChains(driver)
# actions.context_click(nav_link).perform()
# time.sleep(1)

#Drag and Drop use this website for this https://testautomationpractice.blogspot.com/

# Draggable = driver.find_element(By.ID,"draggable")
# Droppable  = driver.find_element(By.ID,"droppable")
#
# actions = ActionChains(driver)
# actions.move_to_element(Draggable).perform()
# time.sleep(1)
# actions.click_and_hold(Draggable).move_to_element(Droppable).release().perform()
# time.sleep(1)

#Dropdown using index and value and text
# dropdown = driver.find_element(By.ID,"drop1")
# select = Select(dropdown)
# select.select_by_index(0)
# time.sleep(1)
# select.select_by_value("jkl")
# time.sleep(1)
# select.select_by_visible_text("doc 4")
# time.sleep(1)

# Keyboard inputs Enter, tAB, Escape, Shift, CTRL(KEYDOWN), ALT, BACKSPACE, DELETE

# driver.find_element(By.NAME,"q").send_keys("sankar")
# actions = ActionChains(driver)
# actions.send_keys(Keys.ENTER).perform()
# time.sleep(1)

#without Select

# dropdown  = driver.find_element(By.XPATH,"//select[@id='country']")
# dropdown.click()
# select = Select(dropdown)
# select.select_by_value("canada")
# time.sleep(10)

#MultiSelect with loop and deleslet

# multiselect = driver.find_element(By.ID, "multiselect1")
#
# # Create Select object
# select = Select(multiselect)
#
# # Check if it is multiselect (NO brackets)
# print("Is multiselect:", select.is_multiple)
#
# # Select multiple options
# select.select_by_visible_text("Swift")
# select.select_by_visible_text("Hyundai")
# select.select_by_visible_text("Audi")
# time.sleep(2)
#
# # Print selected options
# print("Selected options:")
# for option in select.all_selected_options:
#     print(option.text)
#
# # Deselect one option
# select.deselect_by_visible_text("Hyundai")
# time.sleep(2)
#
# # Print after deselect
# print("After deselecting Hyundai:")
# for option in select.all_selected_options:
#     print(option.text)
#
# # Deselect all options
# select.deselect_all()
# time.sleep(2)
#
# driver.quit()

#Multiselect along with Checkboxes

# Find all checkboxes

# checkboxes = driver.find_elements(By.CLASS_NAME, "form-check-input")
#
# # Days you want to select
# days_to_select = ["sunday", "tuesday", "friday"]
#
# for checkbox in checkboxes:
#     value = checkbox.get_attribute("value")
#     if value.lower() in days_to_select:
#         checkbox.click()
#
# time.sleep(3)
# driver.quit()

