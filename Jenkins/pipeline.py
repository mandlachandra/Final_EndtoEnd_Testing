# 1. Pre-requisites
#
# Jenkins Installed (with access to Git repo)
#
# Plugins installed:
#
# Git Plugin
#
# Allure Jenkins Plugin
#
# HTML Publisher Plugin
#
# Selenium Grid running (Hub + Nodes)
#
# Python & required packages installed on Jenkins machine
#
# 🔹 2. Jenkinsfile (Declarative Pipeline)
#
# Create a file named Jenkinsfile at the root of your repo:
#
# pipeline {
#     agent any
#
#     tools {
#         python 'Python3'   // Define Python installation name from Jenkins Global Tool Config
#     }
#
#     stages {
#         stage('Checkout') {
#             steps {
#                 git branch: 'main', url: 'https://github.com/your-username/selenium-pytest-grid.git'
#             }
#         }
#
#         stage('Install Dependencies') {
#             steps {
#                 sh 'pip install --upgrade pip'
#                 sh 'pip install -r requirements.txt'
#             }
#         }
#
#         stage('Run Tests') {
#             steps {
#                 sh '''
#                 pytest -n 4 -v \
#                 --alluredir=reports/allure-results \
#                 --html=reports/report.html
#                 '''
#             }
#         }
#
#         stage('Publish Reports') {
#             steps {
#                 allure([
#                     includeProperties: false,
#                     jdk: '',
#                     results: [[path: "reports/allure-results"]]
#                 ])
#                 publishHTML([allowMissing: false,
#                              alwaysLinkToLastBuild: true,
#                              keepAll: true,
#                              reportDir: 'reports',
#                              reportFiles: 'report.html',
#                              reportName: 'Pytest HTML Report'])
#             }
#         }
#     }
#
#     post {
#         always {
#             echo "Cleaning workspace..."
#             deleteDir()
#         }
#     }
# }
#
# 🔹 3. Git Repo Structure
# selenium-pytest-grid/
# │── Jenkinsfile
# │── conftest.py
# │── requirements.txt
# │── pytest.ini
# │── tests/
# │   ├── test_homepage.py
# │   ├── test_plp.py
#
# 🔹 4. Configure Jenkins Pipeline Job
#
# In Jenkins → New Item → Pipeline
#
# Name it: Selenium-Pytest-CI
#
# Under Pipeline → Definition, select Pipeline script from SCM
#
# SCM: Git
#
# Repo URL: https://github.com/your-username/selenium-pytest-grid.git
#
# Script Path: Jenkinsfile
#
# Save & Build → Jenkins will:
#
# Clone repo
#
# Install dependencies
#
# Run tests on Selenium Grid (parallel, cross-browser)
#
# Publish HTML + Allure reports
#
# 🔹 5. Trigger CI/CD Automatically
#
# Option 1: Poll SCM
#
# In job config → "Poll SCM" → H/5 * * * * (every 5 min)
#
# Option 2: Webhooks from GitHub/GitLab
#
# Add Jenkins webhook in your repo → triggers build on every push/PR
#
# 🔹 6. Reports in Jenkins
#
# HTML Report: Shows test results (passed/failed/skipped)
#
# Allure Report: Detailed results (with graphs, timelines, steps, screenshots)
#
# ✅ Final Workflow:
#
# Developer pushes code → GitHub
#
# Jenkins auto-triggers pipeline
#
# Tests run on Selenium Grid (cross-browser + parallel)
#
# Jenkins publishes Allure + HTML reports
#
# You + team get visual report of pass/fail