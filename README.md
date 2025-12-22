\# 📚 Bookswagon E-Commerce Automation Framework



!\[Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge\&logo=python)

!\[Selenium](https://img.shields.io/badge/Selenium-4.x-green?style=for-the-badge\&logo=selenium)

!\[Pytest](https://img.shields.io/badge/Pytest-8.x-yellow?style=for-the-badge\&logo=pytest)

!\[Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-red?style=for-the-badge\&logo=jenkins)



\## 📖 Project Overview

This is a robust \*\*Hybrid Automation Framework\*\* designed to automate the regression testing of the E-Commerce application \*\*\[Bookswagon.com](https://www.bookswagon.com/)\*\*. 



The framework is built using \*\*Python and Selenium WebDriver\*\*, implementing the \*\*Page Object Model (POM)\*\* design pattern to ensure scalability and maintainability. It features Data-Driven Testing (DDT), comprehensive logging, and rich HTML reporting via Allure.



---



\## 🚀 Key Features

\* \*\*Architecture:\*\* Page Object Model (POM) with Layered Architecture.

\* \*\*Test Runner:\*\* Pytest with Fixtures (`conftest.py`) for efficient setup/teardown.

\* \*\*Data-Driven:\*\* Reads test data (Usernames/Passwords) from \*\*Excel\*\* using `openpyxl`.

\* \*\*Reporting:\*\* Integrated \*\*Allure Reports\*\* with \*\*automatic screenshots on failure\*\*.

\* \*\*Traceability:\*\* Custom Logging utility to track execution steps in real-time.

\* \*\*Performance:\*\* Supports \*\*Parallel Execution\*\* using `pytest-xdist` to reduce test execution time.

\* \*\*CI/CD:\*\* Jenkins pipeline configured for nightly regression builds (`Jenkinsfile` included).

\* \*\*Jira Integration:\*\* Maps automated tests to Jira tickets using custom markers.

\* \*\*Cross-Browser:\*\* Supports Chrome, Firefox, and Headless execution.



---



\## 📂 Project Directory Structure

```text

test\_automation\_framework/

├── config/                 # Configuration files (URL, Browser, Timeouts)

│   ├── config.yaml

│   └── test\_urls.yaml

├── pages/                  # Page Object Classes (Locators \& Actions)

│   ├── base\_page.py        # Parent class (Common Selenium Wrappers)

│   ├── login\_page.py

│   ├── home\_page.py

│   └── search\_page.py

├── tests/                  # Test Scripts (Pytest)

│   ├── conftest.py         # Global Fixtures \& Hooks

│   ├── base\_test.py

│   ├── test\_login.py

│   └── test\_functional\_suite.py

├── test\_data/              # External Data Sources

│   └── login\_data.xlsx     # Excel file for Data-Driven Testing

├── utils/                  # Utility Scripts

│   ├── driver\_manager.py   # Browser Driver setup

│   ├── excel\_reader.py     # Excel Parsing logic

│   └── logger.py           # Logging configuration

├── reports/                # Test Results

│   ├── logs/               # Execution log files

│   └── allure-results/     # Raw Allure JSON/XML data

├── requirements.txt        # Project Dependencies

├── pytest.ini              # Pytest Configuration (Markers, CLI args)

└── Jenkinsfile             # CI/CD Pipeline Script

