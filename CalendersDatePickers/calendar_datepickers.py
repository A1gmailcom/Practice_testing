import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)
#SO here typing date in input feild manually and pressing the ENTER keyword
# inputDate = driver.find_element(By.XPATH,"//input[@id='datepicker']")
# inputDate.click()
# inputDate.clear()
# inputDate.send_keys("12/12/2023")
# inputDate.send_keys(Keys.ENTER)
# time.sleep(10)

#So here clicking in input and select the particular date from the calender for example 16th Dec of currebnt month
# inputDate = driver.find_element(By.XPATH,"//input[@id='datepicker']")
# inputDate.click()
# Selected_Date = driver.find_element(By.XPATH,"//table//tbody//tr//td//a[text()='16']")
# Selected_Date.click()
# time.sleep(10)


#So here ib this code i have done is like selecting the future and past dates form the calendar
# inputDate = driver.find_element(By.XPATH,"//input[@id='datepicker']")
# inputDate.click()
# target_month_year = "November 2026"
#
# while True:
#     current_month_year = driver.find_element(By.XPATH, "//div[@class='ui-datepicker-title']").text
#     if current_month_year == target_month_year:
#         break
#     else:
#         driver.find_element(By.XPATH, "//a//span[text()='Next']").click()
#         time.sleep(1)
# driver.find_element(By.XPATH, "//table//tbody//tr//td//a[text()='30']").click()
# time.sleep(8)


#so this type is range calendars form -> To calendar range ones
inputDate = driver.find_element(By.XPATH,"//div[@class='date-picker-box']")
inputDate.click()
time.sleep(1)

start_date = driver.find_element(By.ID, "start-date")
end_date = driver.find_element(By.ID, "end-date")
submit_btn = driver.find_element(By.CLASS_NAME, "submit-btn")
result = driver.find_element(By.ID, "result")

# ---------- INVALID RANGE ----------
start_date.clear()
start_date.send_keys("30-11-2025")

end_date.clear()
end_date.send_keys("28-11-2025")

submit_btn.click()
time.sleep(1)
print("Invalid:", result.text)

# ---------- VALID RANGE ----------
start_date.clear()
start_date.send_keys("30-11-2025")

end_date.clear()
end_date.send_keys("05-12-2025")

submit_btn.click()
time.sleep(1)
print("Valid:", result.text)

time.sleep(5)
driver.quit()