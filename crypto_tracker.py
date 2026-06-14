from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://coinmarketcap.com")
time.sleep(10)

coins = driver.find_elements(By.XPATH, "//p")

prices = driver.find_elements(
    By.XPATH,
    "//span[contains(text(),'$')]"
)

print("Crypto Tracker")
print("----------------")

for i in range(5):
    print(
        coins[i].text,
        ":",
        prices[i].text
    )

driver.quit()