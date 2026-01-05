from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://omayo.blogspot.com/")

current_window = driver.current_window_handle
driver.find_element(By.ID,"selenium143").click()
all_windows = driver.window_handles
for w in all_windows:
    if w != current_window:
        driver.switch_to.window(w)
        break
driver.close()
driver.switch_to.window(current_window)