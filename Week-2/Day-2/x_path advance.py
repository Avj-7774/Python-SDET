from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#launch chrome browser
driver = webdriver.Chrome()

#open website
driver.get("https://testautomationpractice.blogspot.com/")

#maximize browser
driver.maximize_window()

time.sleep(2)



#==================================================
# 1. contains() -> partial attribute matching
#==================================================

name_field = driver.find_element(
    By.XPATH,
    "//input[contains(@id,'name')]"
)

name_field.send_keys("Arun")
time.sleep(5)
print("contains() XPath execuetd")

#=============================================================
#2. starts-with() -> Match beginning of attribute
#=============================================================

email_field = driver.find_element(By.XPATH,"//input[starts-with(@id,'email')]")
email_field.send_keys("test@gmail.com")
time.sleep(5)
print("starts-with() XPath executed")

#===================================================================
#3. text() -> Exact visible text match
#===================================================================

wiki_link = driver.find_element(By.XPATH, "//a[text()= 'GUI Elements']")
time.sleep(5)
print("Exact text matched:", wiki_link.text)

#============================================
# 4. normalize - space()
#Removes unnecessary spaces
#=============================================

header = driver.find_element(By.XPATH,"//h1[normalize-space()='Automation Testing Practice']")
time.sleep(5)
print("normalize-space() executed:", header.text)

#===========================================
# 5. parent axis
# Move one level upward
#============================================

parent_element = driver.find_element(By.XPATH,"//input[@id='name']/parent::div")
#//input: Finds any <input> element on the page.[2id='name']
#filters for the ID matching"name".

print("patent axis executed")

#--------------------------------------------------
# 6. form: Limits the search 
#--------------------------------------------------

ancestor_element = driver.find_element(By.XPATH,"//input[@id='email]/ancestor::form" )
print("Ancestor axis executed")

#==============================================================
# 7. child axis
# /: steps down exactly one level in the HTML tree structure.
# child::h2: Restrics the search specifically to an <h2> tag at
#==============================================================

child_element = driver.find_element(By.XPATH,"//div[@class='widhet-content']/child::h2]")
print("Child axis excuted")