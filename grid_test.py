from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Change this path to your HTML file location
HTML_PATH = "file:///Z:/search_page.html"

# Selenium Grid Hub URL
grid_url = "http://localhost:4444"

# ---------- Run on Chrome ----------
print("Running on Chrome...")

chrome_options = webdriver.ChromeOptions()

driver = webdriver.Remote(
    command_executor=grid_url,
    options=chrome_options
)

driver.get(HTML_PATH)
driver.maximize_window()
time.sleep(2)

search_box = driver.find_element(By.ID, "searchBox")
search_box.send_keys("Selenium Grid Tutorial")
time.sleep(1)

driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)

print("Output (Chrome):", driver.find_element(By.ID, "result").text)

driver.quit()


# ---------- Run on Firefox ----------
print("Running on Firefox...")

firefox_options = webdriver.FirefoxOptions()

driver = webdriver.Remote(
    command_executor=grid_url,
    options=firefox_options
)

driver.get(HTML_PATH)
driver.maximize_window()
time.sleep(2)

search_box = driver.find_element(By.ID, "searchBox")
search_box.send_keys("Remote Execution Test")
time.sleep(1)

driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)

print("Output (Firefox):", driver.find_element(By.ID, "result").text)

driver.quit()
