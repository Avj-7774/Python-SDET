from selenium import webdriver
from selenium.webdriver.common.keys import Keys # Is class provide keys into the keyboard.
from selenium.webdriver.common.by import By #by class using to locate element within the document   

driver = webdriver.Chrome()
driver.get("http://www.python.org")
assert "Python" in driver.title
elem = driver.find_element(By.NAME, "q") # find element will give the single matching element
elem.clear()   
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)
assert "No results found" not in driver.page_source
driver.close