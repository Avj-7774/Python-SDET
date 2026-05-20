from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import selenium.webdriver.support.ui


driver = webdriver.Chrome()
driver.get("https://google.com") #navigates to Google
time.sleep(20)
driver.get("https://youtube.com")
time.sleep(20)
driver.back()
#driver.forward()
time.sleep(20)
driver.quit()