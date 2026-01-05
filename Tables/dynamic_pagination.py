import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)

# -------- GET PAGINATION LINKS --------
pages = driver.find_elements(By.XPATH, "//ul[@id='pagination']//a")
total_pages = len(pages)

target_name = "Fitness Tracker"   # <-- ONLY INPUT YOU CHANGE

for page_index in range(total_pages):

    pages = driver.find_elements(By.XPATH, "//ul[@id='pagination']//a")
    pages[page_index].click()
    time.sleep(1)

    rows = driver.find_elements(By.XPATH, "//table[@id='productTable']/tbody/tr")

    for row in rows:
        if target_name in row.text:
            print(row.text)   # PRINT ONLY THIS ROW

            row.find_element(
                By.XPATH, ".//input[@type='checkbox']"
            ).click()         # CLICK ONLY THIS CHECKBOX

            time.sleep(5)
            driver.quit()
            exit()
