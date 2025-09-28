#1. Validating Multiple Menu Items
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
menu_items = driver.findelement(By.XPATH,"")

for item in menu_items:
    print("checking:",item.text)
    item.click()
    assert driver.title!= ""
    driver.back()

#2. Adding Multiple Products to Cart
products = ["yarn","paint","brush","book"]

for product in products:
    search_box = driver.find_element(By.ID,"search-input")
    search_box.clear()
    search_box.send_keys(product)
    search_box.send_keys(Keys.ENTER)

    driver.find_element(By.XPATH,"product-card").click()
    driver.find_element(By.XPATH,"add-to-cart").click()
    driver.back()

#3. Validating Broken Links (Regression Use Case)
links = driver.find_elements(By.TAG_NAME,"a")

for link in links:
    url = link.get_attribute("href")
    if url:
        response= requests.head(url)
        print(url,response.status_code)
        assert response.status_code<400

#4. Checking Multiple Promo Codes / Coupons
coupon_codes = ["SAVE10","FALL20","NEWCUSTOMER","FLAT25"]
for code in coupon_codes:
    driver.find_element(By.ID,"").clear()
    driver.find_element(By.ID,"").send_keys(code)
    driver.find_element(By.ID,"").click()

    message = driver.find_element(By.CSS_SELECTOR,"coupon-message").text
    print(f"coupon {code}:{message}")

#6. Validating All Filters on Product Listing Page
#Filter like Brand,price and color can be applied in a loop
filters = driver.find_elements(By.CSS_SELECTOR,"")
for filter_option in filters:
    filter_option.click()
    time.sleep(2) #wait for products to refresh
    assert len(driver.find_element(By.CSS_SELECTOR,"")>0)
    filter_option.click()


