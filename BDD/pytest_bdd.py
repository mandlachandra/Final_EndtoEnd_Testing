# 1. What is BDD in testing?
#
# Answer:
# BDD (Behavior Driven Development) is a software development approach where test scenarios are written in natural language (Gherkin syntax) so both business stakeholders and technical teams can understand them.
# Example:
#
# Scenario: Successful login
#   Given user is on login page
#   When user enters valid credentials
#   Then user should be redirected to homepage
#
# 2. How does BDD differ from TDD?
#
# Answer:
#
# TDD → Write test cases before code, usually technical unit tests.
#
# BDD → Write behavior (user stories in Gherkin) first, then implement step definitions and automation code.
# BDD is more business-readable than TDD.
#
# 3. Which Python libraries are used for BDD?
#
# Answer:
#
# pytest-bdd (popular for integrating with Pytest)
#
# behave (standalone BDD framework in Python)
#
# radish (less common)
#
# 4. What are Gherkin keywords in BDD?
#
# Answer:
#
# Feature → Describes functionality
#
# Scenario → Specific example/test case
#
# Given → Pre-condition
#
# When → Action
#
# Then → Expected outcome
#
# And / But → Additional steps
#
# 5. How do you write a Feature file in Pytest-BDD?
#
# Answer:
# Example login.feature:
#
# Feature: Login functionality
#   Scenario: Valid login
#     Given user is on login page
#     When user enters "testuser" and "password123"
#     Then user should see homepage
#
# 6. How do you map Gherkin steps to Python code in pytest-bdd?
#
# Answer:
#
# from pytest_bdd import scenarios, given, when, then
#
# scenarios("login.feature")
#
# @given("user is on login page")
# def open_login(browser):
#     browser.get("https://example.com/login")
#
# @when('user enters "testuser" and "password123"')
# def enter_credentials(browser):
#     # enter credentials
#
# @then("user should see homepage")
# def verify_homepage(browser):
#     assert "Home" in browser.title
#
# 7. How do you share fixtures between step definitions in Pytest-BDD?
#
# Answer:
# Use pytest fixtures in conftest.py and inject them into step definitions.
#
# @pytest.fixture
# def browser():
#     driver = webdriver.Chrome()
#     yield driver
#     driver.quit()
#
# 8. How do you run BDD tests in parallel in Pytest?
#
# Answer:
# Use pytest-xdist:
#
# pytest -n 4
#
#
# This runs feature scenarios in parallel.
#
# 9. How do you run tests for only one feature file in Pytest-BDD?
#
# Answer:
#
# pytest tests/features/login.feature
#
# 10. How do you tag scenarios in BDD?
#
# Answer (login.feature):
#
# @smoke
# Scenario: Valid login
#   Given user is on login page
#   When user enters valid credentials
#   Then user should see homepage
#
#
# Run by tag:
#
# pytest -k "smoke"
#
# 11. How do you handle parameterization in BDD?
#
# Answer (feature file):
#
# Scenario Outline: Login with different users
#   Given user is on login page
#   When user enters "<username>" and "<password>"
#   Then user should see homepage
#
#   Examples:
#     | username  | password   |
#     | testuser1 | pass123    |
#     | testuser2 | pass456    |
#
#
# In step definition, capture parameters:
#
# @when('user enters "<username>" and "<password>"')
# def enter_credentials(username, password):
#     ...
#
# 12. How do you generate reports in pytest-bdd?
#
# Answer:
#
# Allure Reports (most popular)
#
# pytest --alluredir=reports/
# allure serve reports/
#
# 13. How do you manage hooks in Pytest-BDD?
#
# Answer:
# Hooks allow actions before/after scenario or step.
#
# from pytest_bdd import before_scenario, after_scenario
#
# @before_scenario
# def setup_scenario(context):
#     print("Before scenario")
#
# @after_scenario
# def teardown_scenario(context):
#     print("After scenario")
#
# 14. How do you integrate Pytest-BDD with Selenium?
#
# Answer:
# Use Selenium WebDriver inside fixtures and call them in step definitions. Example:
#
# @given("user is on login page")
# def login_page(browser):
#     browser.get("https://example.com/login")
#
# 15. How do you rerun failed scenarios in Pytest-BDD?
#
# Answer:
# Use pytest-rerunfailures plugin:
#
# pytest --reruns 3
#
# 16. Can we chain test cases in BDD (output of one test as input to another)?
#
# Answer:
# Yes. Use shared fixtures/context in Pytest-BDD.
# Example: Save auth token in one step and reuse in another scenario.
#
# 17. What is Scenario Outline in BDD?
#
# Answer:
# A Scenario Outline allows running the same test with multiple datasets.
# It uses Examples table to pass data.
#
# 18. How do you handle API testing with Pytest-BDD?
#
# Answer:
#
# Write Gherkin steps for API scenarios
#
# Use requests module in step definitions
#
# @when("user calls login API")
# def call_login_api():
#     response = requests.post("https://api.example.com/login", json={"user": "test", "pass": "123"})
#     return response
#
# 19. How do you organize Pytest-BDD project structure?
#
# Answer:
# Typical structure:
#
# tests/
#  ├── features/
#  │    └── login.feature
#  ├── step_defs/
#  │    └── test_login.py
#  ├── conftest.py
#  └── utils/
#
# 20. How do you integrate Pytest-BDD with Jenkins CI/CD?
#
# Answer:
#
# Add pytest-bdd tests in repo
#
# Configure Jenkins pipeline with:
#
# pytest --alluredir=reports/
# allure generate reports/ -o allure-report --clean
#
#
# Publish Allure Reports plugin in Jenkins