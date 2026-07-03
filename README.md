# Playwright UI Report Screenshot Failed

This is a QA automation portfolio project using **Playwright**, **pytest**, and **pytest-html**.

The project demonstrates UI automation testing for a login flow, HTML test report generation, and automatic screenshot capture when a test case fails.

## Project Purpose

The main goal of this project is to demonstrate how a QA engineer can:

- Automate browser-based UI test cases with Playwright
- Structure tests using pytest
- Apply the Page Object Model pattern
- Generate an HTML test report
- Capture screenshots automatically when a test fails
- Separate normal test execution from intentional failed-case demonstration

## Tech Stack

- Python 3.13
- pytest
- Playwright
- pytest-html
- pytest-metadata
- SauceDemo test website

## Test Target

Website:

```text
https://www.saucedemo.com/
```

## Test Scenarios

| Test Case | Description | Expected Result |
|---|---|---|
| `test_login_success_with_valid_user` | Login with valid username and password | User is redirected to inventory page |
| `test_login_failed_with_wrong_password` | Login with valid username and wrong password | Error message is displayed |
| `test_login_failed_with_empty_username` | Login with empty username | Username required error is displayed |
| `test_product_list_visible_after_login` | Login successfully and check product list | Product list is visible |
| `test_failed_screenshot_demo` | Intentional failed test for screenshot demo | Test fails and screenshot is captured |

## Project Structure

```text
playwright-ui-report-screenshot-failed/
├── .gitignore
├── README.md
├── conftest.py
├── pytest.ini
├── requirements.txt
├── pages/
│   ├── __init__.py
│   └── login_page.py
├── tests/
│   ├── __init__.py
│   └── test_login.py
└── reports/
    └── screenshots/
```

## Setup

Create and activate a virtual environment:

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

Install Playwright browser:

```bash
playwright install chromium
```

## Run Normal Test Cases

The intentional failed test is excluded by marker filtering:

```bash
./.venv/bin/python -m pytest -m "not failed_demo"
```

Expected result:

```text
4 passed, 1 deselected
```

## Run Failed Screenshot Demo

This command runs only the intentional failed test case:

```bash
./.venv/bin/python -m pytest -m failed_demo
```

Expected result:

```text
1 failed, 4 deselected
```

This failure is expected.  
The purpose is to demonstrate that the framework can automatically capture a screenshot when a UI test fails.

## HTML Report

After running tests, an HTML report is generated at:

```text
reports/report.html
```

Open the report:

```bash
open reports/report.html
```

## Screenshot Capture

When a test fails, a screenshot is saved under:

```text
reports/screenshots/
```

The failed screenshot is also embedded into the HTML report.

## Important Notes

Generated reports, screenshots, cache files, and virtual environment files are ignored by Git.

Ignored files include:

```text
.venv/
.pytest_cache/
__pycache__/
reports/report.html
reports/screenshots/*.png
```

## Portfolio Highlight

This project shows more than basic UI automation.

It demonstrates a practical QA workflow where test execution produces readable evidence through:

- HTML test reports
- failed-case screenshots
- Page Object Model structure
- pytest marker-based test separation

This makes the project closer to a real QA automation workflow, where test results must be traceable and reviewable.    