from selenium import webdriver
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://google.com")
print(driver.title)
driver.quit

# python command --> selenium API -> HTTP request --> ChromeDriver -> Chrome browser