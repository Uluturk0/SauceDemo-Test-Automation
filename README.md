# 🛒 SauceDemo Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.6+-green.svg)
![Pytest](https://img.shields.io/badge/Pytest-Framework-orange.svg)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-brightgreen.svg)

This project is a robust, scalable, and modular **Test Automation Framework** designed for the E-Commerce website [SauceDemo](https://www.saucedemo.com/).

It is built using **Python**, **Selenium WebDriver**, and the **Page Object Model (POM)** design pattern to ensure maintainability and readability.

---

## 🌟 Key Features
- **CI/CD Integration:** Automated test execution via **GitHub Actions** on every push.
- **Headless Mode:** Native support for headless execution (ideal for CI/CD pipelines).
- **Parallel Execution:** Thread-safe screenshot generation and xdist support.
- **Advanced Reporting:** Daily structured HTML reports with embedded base64 screenshots on failure.
- **Factory Pattern:** Clean browser instantiation for Chrome, Firefox, and Edge.

---

## 🏗️ Architecture (Page Object Model)

The framework is structured to separate test logic from page mechanics:

- **`pages/`**: Contains Page Objects (Locators & Actions).
  - `BasePage`: Core Selenium wrappers (Wait mechanisms, Click, Type).
  - `LoginPage`, `InventoryPage`, `CheckoutPage`...
- **`tests/`**: Contains actual test scenarios (Pytest).
- **`data/`**: External test data (JSON) to drive tests without hardcoding.
- **`conftest.py`**: Configuration for Browser setup, Factory Pattern, Reporting, and Screenshots.

---

## 🧪 Test Scenarios Covered

### 1. Authentication (`test_auth.py`)
- ✅ **Valid Login:** Verifies successful login redirects to inventory.
- 🚫 **Locked Out User:** Verifies error message for blocked accounts.

### 2. Inventory & Navigation (`test_inventory.py`)
- 🔢 **Sorting:** Verifies "Price (Low to High)" sorting logic.
- 🛒 **Cart Persistence:** Ensures items remain in the cart after logout/login.
- 🔍 **Product Details:** Navigates to product detail page and back.
- 🎨 **UI State:** Checks "Add to Cart" button changes to "Remove".

### 3. Checkout Flow (`test_checkout.py`)
- 🏆 **E2E Purchase:** Full flow from Login -> Add to Cart -> Checkout -> Finish.
- ⚠️ **Negative Testing:** Verifies error validation (e.g., Missing Zip Code).

---

## 🚀 How to Run

### Prerequisites
1. Install Python 3.x
2. Install dependencies:
   ```bash
   pip install -r requirements.txt