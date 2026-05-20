from selenium import webdriver
from selenium.webdriver.chrome.service import service  # service is the class that we used to handle browser communication between seleniun and browser

service = Service(executable_path=r"c:Driver\chromedriver-win64\chromedriver.exe")

driver = webdriver.chrome(service=service)

driver.get("https://google.com")