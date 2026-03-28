from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver =webdriver.Chrome()

driver.get("https://www.vogue.in/")
driver.maximize_window()
action = ActionChains(driver)
time.sleep(2)

shopping = driver.find_element(By.XPATH,'//a[text()="Shopping"]').click()
time.sleep(2)

olive= driver.find_element(By.XPATH,'//div[@id="69845cc157840edfb23334e7"]')
action.scroll_to_element(olive).perform()
olive.click()
time.sleep(2)

windows = driver.window_handles
driver.switch_to.window(windows[1])
time.sleep(3)


name = driver.find_element(By.XPATH,'//div[@class="d-flex justify-content-between align-items-center pt-3 pb-2"]').text
time.sleep(2)

price= driver.find_element(By.XPATH,'//span[@class="product-price-final product-price-final-sale"]').text
time.sleep(2)


print(f'Name: {name}, Price: {price}')

driver.close()