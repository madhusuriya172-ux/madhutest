import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Static.html")
driver.maximize_window()

time.sleep(3)
a = driver.find_element(By.XPATH, "//img[@id='angular']")
c = driver.find_element(By.XPATH, "//img[@id='mongo']")
b = driver.find_element(By.XPATH, "//div[@id='droparea']")

try:
    ActionChains(driver).drag_and_drop(a,b).perform()
    ActionChains(driver).drag_and_drop(c,b).perform()
except Exception:
    pass
time.sleep(2)
print("Drag and drop successfully")
driver.quit()

