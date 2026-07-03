# Playwright UI Regression Failure Evidence

This is a QA automation portfolio project using **Playwright**, **pytest**, and **pytest-html**.

The project demonstrates a UI regression testing workflow from a black-box QA perspective.  
It does not assume which test case will fail. Instead, all test cases are written with valid expected results. If any test fails during execution, the framework automatically captures a screenshot and embeds it into the HTML report.

## Project Purpose

The main goal of this project is to demonstrate how a QA engineer can:

- Automate browser-based UI regression test cases with Playwright
- Structure test cases using pytest
- Apply the Page Object Model pattern
- Generate an HTML test report
- Capture screenshots automatically on unexpected test failures
- Keep test evidence traceable and reviewable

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
| `test_login_success_with_valid_user` | Login with valid username and password | User is redirected to the inventory page |
| `test_login_failed_with_wrong_password` | Login with a valid username and wrong password | Error message is displayed |
| `test_login_failed_with_empty_username` | Login with an empty username | Username required error is displayed |
| `test_product_list_visible_after_login` | Login successfully and check the product list | Product list is visible |

## Project Structure

```text
playwright-ui-regression-failure-evidence/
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

## Run Tests

Run the full regression test suite:

```bash
./.venv/bin/python -m pytest
```

Expected result:

```text
4 passed
```

## HTML Report

After running tests, an HTML report is generated at:

```text
reports/report.html
```

Open the report:

```bash
open reports/report.html
```

## Failure Screenshot Capture

The framework captures screenshots only when a test fails unexpectedly during execution.

Screenshot logic is implemented in `conftest.py` through the pytest hook:

```python
if report.when == "call" and report.failed:
    page.screenshot(...)
```

When a failure occurs:

- A screenshot is saved under `reports/screenshots/`
- The screenshot is embedded into `reports/report.html`
- The failed test can be reviewed with both error logs and visual evidence

## Git Ignore Policy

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

This project is designed as a regression testing portfolio, not a forced-failure demo.

All test cases are based on valid functional expectations.  
The screenshot mechanism is used as a failure evidence system: it activates only when an actual regression or unexpected test failure occurs.

This makes the project closer to a real QA automation workflow, where test results must be traceable, reviewable, and useful for debugging.