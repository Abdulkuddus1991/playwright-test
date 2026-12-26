# SauceDemo E‑Commerce Web Application – Playwright (Python) Test Automation Project

## 📋 Project Overview
This end‑to‑end regression automation project validates the core business flows of the SauceDemo e‑commerce demo website. The suite includes 16 automated test cases covering user login, product sorting, product search, add‑to‑cart, checkout and order completion, with CI/CD configured through GitHub Actions.

## 🔗 Test Environment
- **Base URL:** https://www.saucedemo.com
- **Test Credentials:**
  - Usernames: `standard_user` | `locked_out_user` 
  - Password (all users): `secret_sauce`

## 🛠️ Technologies Used
- **Language:** Python
- **Automation:** Playwright
- **Test Framework:** Pytest
- **CI/CD:** GitHub Actions
- **Reporting:** Allure Report
- **Features:** Automatic screenshot, video, and trace capture on test failures

## ✅ Test Scope
1. User Login
2. Product Sorting
3. Product Search
4. Add Product to Cart
5. Checkout Process
6. Order Completion

## 🔄 Test Workflow
1. Launch browser using Playwright
2. Navigate to SauceDemo website
3. Execute the complete regression suite of **16 test cases**
4. Automatically capture screenshots, videos, and traces for failed test cases
5. Generate interactive Allure HTML test report
6. GitHub Actions automatically runs the test suite on every new code push

## 🎬 Test Execution Video

https://github.com/user-attachments/assets/144a5d1a-3948-4863-85e6-91d938ce8efc


## 📊 Test Report Photos
<img width="952" height="500" alt="Screenshot 2026-12-25 085843" src="https://github.com/user-attachments/assets/bc2eec9c-5d23-41be-b34c-90174aeec4e6" />

<img width="952" height="500" alt="Screenshot 2026-12-25 085642" src="https://github.com/user-attachments/assets/b8183e42-bed0-4bc7-8429-1c93339837fe" />

## 📊 Test Execution Photos at GitHub Action
<img width="952" height="500" alt="Screenshot 2026-12-26 180925" src="https://github.com/user-attachments/assets/c04e06e4-75a1-47e4-b39b-0a2e3e22aadb" />



## 📦 How to Run Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Run full regression tests with Allure results
pytest Test/regression_tests/ --alluredir=allure-results

# Generate & open Allure report
allure serve allure-results
