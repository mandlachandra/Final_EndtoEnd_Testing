# 1. Jenkins Pipeline Approaches
#
# DevOps can create pipelines in two ways:
#
# Pipeline Script (Jenkins UI) → manually write pipeline in Jenkins job.
#
# Jenkinsfile (Pipeline as Code) → stored inside your repo. (⚡ preferred in real projects).
#
# 🔹 2. Typical Jenkins Pipeline Stages for Automation Tests
#
# A pipeline usually has these stages:
#
# Checkout Code → Pull latest code from GitHub/Bitbucket
#
# Setup Environment → Install Python, dependencies, Selenium, etc.
#
# Run Feature Tests (new sprint work)
#
# Run Regression Tests (full suite)
#
# Publish Reports (HTML/Allure)
#
# Notify Team (Slack/Email)
#
# 🔹 3. Sample Jenkinsfile (Pipeline as Code)
#
# Here’s what DevOps would create for you in repo’s root:
#
# pipeline {
#     agent any   // or agent { label 'selenium-node' }
#
#     tools {
#         python 'Python3'   // Pre-configured Python installation in Jenkins
#     }
#
#     stages {
#         stage('Checkout Code') {
#             steps {
#                 git branch: 'feature/cart-tests',
#                     url: 'https://bitbucket.org/your-org/your-repo.git'
#             }
#         }
#
#         stage('Setup Environment') {
#             steps {
#                 sh '''
#                 python3 -m venv venv
#                 source venv/bin/activate
#                 pip install -r requirements.txt
#                 '''
#             }
#         }
#
#         stage('Run Feature Tests') {
#             steps {
#                 sh '''
#                 source venv/bin/activate
#                 pytest tests/features/ --alluredir=allure-results/feature
#                 '''
#             }
#         }
#
#         stage('Run Regression Tests') {
#             steps {
#                 sh '''
#                 source venv/bin/activate
#                 pytest tests/regression/ --alluredir=allure-results/regression
#                 '''
#             }
#         }
#
#         stage('Publish Allure Reports') {
#             steps {
#                 allure([
#                     includeProperties: false,
#                     jdk: '',
#                     results: [[path: 'allure-results']]
#                 ])
#             }
#         }
#     }
#
#     post {
#         always {
#             junit '**/reports/*.xml' // if using JUnit XML reports
#             emailext (
#                 subject: "Build #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",
#                 body: "Check Jenkins for full report.",
#                 to: "qa-team@company.com"
#             )
#         }
#     }
# }
#
# 🔹 4. DevOps Workflow
# 
# Install plugins → Git, Allure, Email, Pipeline.
#
# Create Jenkins pipeline job → choose "Pipeline script from SCM".
#
# Link repository → GitHub/Bitbucket repo containing Jenkinsfile.
#
# Jenkins automatically pulls and runs pipeline whenever code is pushed (via webhook).
#
# 🔹 5. Benefits
#
# ✅ Full automation of build → test → report
# ✅ Parallel execution (can add parallel {} block in Jenkinsfile)
# ✅ Cross-browser/grid execution supported (via Selenium Grid containers/nodes)
# ✅ No manual job creation needed for each test type