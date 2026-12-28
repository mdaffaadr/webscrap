# importing libraries
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from datasave import save_to_csv
import time

# Web Driver Path
driver_path = "C:/Code/chromedriver.exe"
driver = webdriver.Chrome(driver_path)

# Accessing Websites
driver.get("https://www.facebook.com")

# facebook login
email = driver.find_element(By.NAME, "email")
email.send_keys("daffamohamad23@gmail.com")
password = driver.find_element(By.NAME, "pass")
password.send_keys("")
button = driver.find_element(By.NAME, "login")
button.click()

# facebook group direct
# driver.get("https://www.facebook.com/groups/919751171714554/members")
# time.sleep(5)