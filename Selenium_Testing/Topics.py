# . Browser Initialization & Setup
#
# 🔹 Concepts: Launch browser, set options, quit, headless mode.
#
# Q1. Launch Chrome in headless mode and open Google.
#
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
#
# options = Options()
# options.add_argument("--headless")
# driver = webdriver.Chrome(options=options)
# driver.get("https://www.google.com")
# print("Title:", driver.title)
# driver.quit()
#
#
# Q2. Open a webpage in incognito mode.
#
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
#
# options = Options()
# options.add_argument("--incognito")
# driver = webdriver.Chrome(options=options)
# driver.get("https://www.github.com")
# print(driver.current_url)
# driver.quit()
#
# 2. Locators & Elements
#
# 🔹 Concepts: id, name, xpath, css_selector, link_text.
#
# Q1. Login form using XPath locators.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://example.com/login")
#
# driver.find_element("xpath", "//input[@id='username']").send_keys("admin")
# driver.find_element("xpath", "//input[@id='password']").send_keys("password123")
# driver.find_element("xpath", "//button[@type='submit']").click()
# print("Login attempted.")
# driver.quit()
#
#
# Q2. Extract all links from a page using CSS Selector.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://www.python.org")
#
# links = driver.find_elements("css selector", "a")
# for link in links[:10]:
#     print(link.get_attribute("href"))
# driver.quit()
#
# 3. Waits (Explicit & Implicit)
#
# 🔹 Concepts: time.sleep, implicitly_wait, WebDriverWait.
#
# Q1. Use explicit wait for element to be clickable.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver = webdriver.Chrome()
# driver.get("https://www.selenium.dev")
#
# wait = WebDriverWait(driver, 10)
# download_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Downloads")))
# print(download_link.text)
# driver.quit()
#
#
# Q2. Use implicit wait for dynamic elements.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.implicitly_wait(5)  # waits globally
# driver.get("https://www.wikipedia.org")
# search = driver.find_element("id", "searchInput")
# print(search.is_displayed())
# driver.quit()
#
# 4. Frames & Windows Handling
#
# 🔹 Concepts: switch_to.frame, switch_to.window.
#
# Q1. Switch to frame and extract text.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_iframe")
#
# driver.switch_to.frame("iframeResult")
# iframe = driver.find_element("tag name", "iframe")
# driver.switch_to.frame(iframe)
# print(driver.find_element("tag name", "h1").text)
#
# driver.quit()
#
#
# Q2. Handle multiple windows.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://demoqa.com/browser-windows")
#
# driver.find_element("id", "tabButton").click()
# handles = driver.window_handles
# driver.switch_to.window(handles[1])
# print("Child Window Title:", driver.title)
# driver.close()
# driver.switch_to.window(handles[0])
# print("Back to Parent:", driver.title)
# driver.quit()
#
# 5. Actions (Mouse & Keyboard)
#
# 🔹 Concepts: ActionChains.
#
# Q1. Mouse hover action.
#
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.flipkart.com")
#
# menu = driver.find_element(By.XPATH, "//span[text()='Electronics']")
# actions = ActionChains(driver)
# actions.move_to_element(menu).perform()
# print("Hovered successfully")
# driver.quit()
#
#
# Q2. Drag and drop.
#
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://jqueryui.com/droppable/")
# driver.switch_to.frame(driver.find_element(By.TAG_NAME, "iframe"))
#
# source = driver.find_element(By.ID, "draggable")
# target = driver.find_element(By.ID, "droppable")
#
# actions = ActionChains(driver)
# actions.drag_and_drop(source, target).perform()
# print("Drag and Drop Done")
# driver.quit()
#
# 6. Alerts
#
# 🔹 Concepts: Accept, dismiss, send_keys.
#
# Q1. Handle simple alert.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://demoqa.com/alerts")
# driver.find_element(By.ID, "alertButton").click()
#
# alert = driver.switch_to.alert
# print("Alert Text:", alert.text)
# alert.accept()
# driver.quit()
#
#
# Q2. Handle confirmation alert.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://demoqa.com/alerts")
# driver.find_element(By.ID, "confirmButton").click()
#
# alert = driver.switch_to.alert
# alert.dismiss()
# print("Alert dismissed")
# driver.quit()
#
# 7. Screenshots
#
# Q1. Capture screenshot of full page.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://www.wikipedia.org")
# driver.save_screenshot("wiki.png")
# print("Screenshot saved")
# driver.quit()
#
#
# Q2. Capture element screenshot.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.python.org")
# logo = driver.find_element(By.CLASS_NAME, "python-logo")
# logo.screenshot("logo.png")
# driver.quit()
#
# 8. File Upload & Download
#
# Q1. File upload.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/upload")
# driver.find_element(By.ID, "file-upload").send_keys("C:/Users/mandla/Desktop/test.txt")
# driver.find_element(By.ID, "file-submit").click()
# print("File Uploaded")
# driver.quit()
#
#
# Q2. File download validation (by checking link).
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/download")
# file = driver.find_element(By.XPATH, "//a[contains(text(),'some-file.txt')]")
# print("Download link:", file.get_attribute("href"))
# driver.quit()
#
# 9. Assertions
#
# Q1. Validate page title.
#
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://www.python.org")
# assert "Python" in driver.title
# print("Title Validation Passed")
# driver.quit()
#
#
# Q2. Validate element text.
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get("https://www.python.org")
# download = driver.find_element(By.LINK_TEXT, "Downloads")
# assert download.is_displayed()
# print("Element visible")
# driver.quit()
#
# 10. Data-Driven Testing (Excel/CSV)
#
# Q1. Read test data from CSV and login.
#
# import csv
# from selenium import webdriver
#
# driver = webdriver.Chrome()
# driver.get("https://example.com/login")
#
# with open("data.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         driver.find_element("id", "username").send_keys(row["username"])
#         driver.find_element("id", "password").send_keys(row["password"])
#         driver.find_element("id", "loginBtn").click()
# driver.quit()
#
#
# Q2. Parameterize test cases with pytest.
#
# import pytest
# from selenium import webdriver
#
# @pytest.mark.parametrize("username, password", [
#     ("admin", "admin123"),
#     ("user1", "pass1"),
# ])
# def test_login(username, password):
#     driver = webdriver.Chrome()
#     driver.get("https://example.com/login")
#     driver.find_element("id", "username").send_keys(username)
#     driver.find_element("id", "password").send_keys(password)
#     driver.find_element("id", "loginBtn").click()
#     assert "dashboard" in driver.current_url
#     driver.quit()