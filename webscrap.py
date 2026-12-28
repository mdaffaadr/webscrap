# importing Library
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from datasave import save_to_csv
import time

# ChromeDriver Path
chrome_driver_path = "C:/Code/chromedriver.exe"

# Chrome Configuration Options
chrome_option = Options()
chrome_option.add_argument('--headlesss')
chrome_option.add_argument('--no-sandbox')
chrome_option.add_argument('--disable-dev-shm-usage')

# WebDriver Initialisation
service = Service(chrome_driver_path)
driver = webdriver.Chrome(service= service, options=chrome_option)

# Accessing Websites
driver.get("https://www.facebook.com")

# Printing Page's Title
# print("Page Title : ", driver.title)

email = driver.find_element(By.NAME, "email")
email.send_keys("daffamohamad23@gmail.com")
password = driver.find_element(By.NAME, "pass")
password.send_keys("")
button = driver.find_element(By.NAME, "login")
button.click()

# facebookk group direct
group_url = "https://www.facebook.com/groups/919751171714554/members"
driver.get(group_url)
time.sleep(5)

# page scrolling
for _ in range(10):
  driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
  time.sleep(5)

# scraping members
members = driver.find_elements(By.XPATH, "//a[contains(@href, 'profile.php) or contains(@href, '/user/')]")

# extracting data
# member_names = [member.text for member in members]

# saving data
# save_to_csv(member_names)