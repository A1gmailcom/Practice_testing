import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)

# -------- PRINT HEADERS (ONLY ONCE) --------
headers = driver.find_elements(By.XPATH, "//table[@id='productTable']/thead/tr/th")
for header in headers:
    print(header.text, end=" | ")
print("\n")

# -------- GET PAGINATION LINKS --------
pages = driver.find_elements(By.XPATH, "//ul[@id='pagination']//a")
total_pages = len(pages)
print(total_pages)
# -------- LOOP THROUGH ALL PAGES --------
for page_index in range(total_pages):

    # Re-locate pagination every time
    pages = driver.find_elements(By.XPATH, "//ul[@id='pagination']//a")
    pages[page_index].click()
    time.sleep(1)
    checkboxes = driver.find_elements(By.XPATH, "//table[@id='productTable']/tbody/tr/td[4]/input[@type='checkbox']")
    for i in [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]:
        if i < len(checkboxes):
            checkboxes[i].click()

    rows = driver.find_elements(By.XPATH, "//table[@id='productTable']/tbody/tr")

    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        for cell in cells:
            print(cell.text, end=" | ")
        print()

time.sleep(5)
driver.quit()
