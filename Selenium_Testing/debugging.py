# 1. Read the Error / Logs
#
# Check the stack trace from Pytest, Selenium, or Jenkins console logs.
# 
# Identify where it failed (which line, which test, which element).
#
# 👉 Example:
#
# selenium.common.exceptions.NoSuchElementException: Unable to locate element: {"method":"xpath","selector":"//button[@id='login']"}
#
#
# ➡️ This tells you the locator failed.
#
# 🔹 2. Reproduce Locally
#
# Run the failing test locally (not on Jenkins/Grid).
#
# pytest tests/test_login.py -v -s
#
#
# If it passes locally but fails on Jenkins → environment/config issue.
#
# If it fails both → test/locator/code issue.
#
# 🔹 3. Add Debug Logs
#
# Use print() or logging to trace values.
#
# Example:
#
# print("Username entered:", username)
#
#
# or configure logging:
#
# import logging
# logging.basicConfig(level=logging.INFO)
# logging.info("Navigating to login page")
#
# 🔹 4. Use Breakpoints / Debugger
#
# Add Python pdb or use IDE (PyCharm/VSCode) debugger.
#
# import pdb; pdb.set_trace()
#
#
# Step through code line by line.
#
# 🔹 5. Validate Test Data
#
# Check if test data (Excel, JSON, DB, API response) is valid.
#
# Many failures happen because data isn’t available (wrong credentials, deleted product ID).
#
# 🔹 6. Check Locator Issues
#
# UI changes are a common cause.
#
# Open browser DevTools → re-check your XPath/CSS selector.
#
# Update locators in Page Object file if needed.
#
# 🔹 7. Add Waits (Sync Issues)
#
# Sometimes elements load slowly → NoSuchElementException.
#
# Fix with explicit waits:
#
# WebDriverWait(driver, 10).until(
#     EC.visibility_of_element_located((By.ID, "login"))
# )
#
# 🔹 8. Check Environment / Jenkins Config
#
# If failing only on Jenkins/Grid:
#
# Browser version mismatch?
#
# Driver version mismatch?
#
# Missing dependency (pip install -r requirements.txt not done)?
#
# Headless mode behaving differently?
#
# 🔹 9. Capture Screenshots on Failure
#
# Always take a screenshot when test fails:
#
# driver.save_screenshot("error.png")
#
#
# Attach in HTML/Allure reports → easier to debug UI issues.
#
# 🔹 10. Rerun Strategy
#
# Use pytest rerun plugin for flaky tests:
#
# pytest --reruns 2 --reruns-delay 5
#
#
# If rerun passes, likely a timing issue → fix with waits/stabilization.
#
# ✅ Summary Debugging Approach (Interview Style)
#
# “When I find an error in automation, first I check the stack trace and logs to identify the failing line. Then
# I reproduce the test locally with debug mode, add logs or breakpoints, and validate if the failure is due to data, locator, or sync issues.
# I also check environment differences (browser/driver versions in Jenkins). I capture screenshots for failed steps
# and use Allure/HTML reports for deeper analysis. Finally, I fix the root cause and re-run tests to confirm stability.”