# For basic locators

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver = webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)

    driver.maximize_window()

    username_filed = driver.find_element(By.ID, "username")
    username_filed.send_key("standard_user")
    time.sleep(5)
    password_filed = driver.find_element(By.NAME, "password")
    password_filed.send_keys("secret_sauce")

    login_button = driver.find_element(By.TAG_NAME, "btn")
    login_button.click()
    time.sleep(10)

    # filed_check = driver.find_element(By.CLASS_NAME, "input-filed")
    # print("class validation successful base detected :", filed_check.tag_name)

    link = driver.find_element(By.LINK_TEXT, "LinkedIn")
    print("Link test discoverd", link.get_attribute("href"))

    
finally:

    driver.quit()
