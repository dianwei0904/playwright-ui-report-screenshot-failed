# Playwright Regression Failure Evidence

A Playwright and Pytest UI automation project that validates SauceDemo login behavior and automatically preserves visual evidence when a test fails. The framework uses Page Object Model for maintainability and embeds failure screenshots into a self-contained HTML report for faster defect analysis.

## What It Demonstrates

| Area | Implementation |
|---|---|
| UI automation | Playwright synchronous API with Chromium |
| Test framework | Pytest |
| Design pattern | Page Object Model |
| Positive coverage | Valid login and inventory visibility |
| Negative coverage | Wrong password and empty username |
| Failure evidence | Full-page screenshot on failed test |
| Reporting | Self-contained pytest-html report |
| Browser lifecycle | Session-scoped browser and per-test context |

## Test Flow

```text
Pytest Test Case
    ↓
Login Page Object
    ↓
Playwright Browser
    ↓
SauceDemo UI
    ↓
Assertion Result
    ├── Passed → Continue
    └── Failed → Capture Screenshot
                    ↓
              Save Evidence File
                    ↓
              Embed in HTML Report
```

## Test Coverage

| Scenario | Expected Result |
|---|---|
| Valid username and password | Redirect to inventory page |
| Wrong password | Authentication error is displayed |
| Empty username | Required-field error is displayed |
| Successful login | Product list is visible |

## Key Engineering Decisions

- `LoginPage` centralizes locators, user actions, and assertions.
- The Chromium browser is created once per test session to reduce repeated startup cost.
- Each test receives a new browser context to isolate cookies and session state.
- Screenshots are captured only when the test call phase fails.
- Screenshot filenames contain the test name and timestamp for traceability.
- Screenshot files are embedded into the HTML report as Base64 data.
- The HTML report is self-contained, making it easier to share without separate assets.
- Screenshot files remain available even if report embedding fails.

## Tech Stack

Python · Pytest · Playwright · pytest-html · Page Object Model

## Project Structure

```text
playwright-ui-regression-failure-evidence/
├── pages/
│   └── login_page.py
├── tests/
│   └── test_login.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

Generated after execution:

```text
reports/
├── report.html
└── screenshots/
    └── <test_name>_<timestamp>.png
```

## Run Locally

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

macOS / Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

The default Pytest configuration automatically generates:

```text
reports/report.html
```

## Failure Evidence Behavior

When a test fails during execution:

1. Pytest retrieves the active Playwright `page` fixture.
2. A full-page screenshot is saved under `reports/screenshots/`.
3. The image is converted to Base64.
4. The screenshot is embedded directly into the pytest-html report.
5. The original screenshot file remains available for separate inspection.

## Current Limitations

- Test execution currently uses Chromium only.
- The browser runs in headless mode.
- Test data and the target URL are defined in code.
- The project covers the login workflow only.
- CI execution, parallel testing, video recording, tracing, and cross-browser matrices are not included.
- The tested website is a public demonstration application and may change independently.

## Portfolio Value

This project demonstrates more than UI interaction automation. It shows how to design test infrastructure that produces actionable failure evidence, isolates test sessions, separates page logic from test cases, and generates a portable report for regression analysis.

## Interview Talking Points

- Why use a new browser context for each test?
- Why keep the browser session-scoped?
- Why capture screenshots only during the call phase?
- Why embed screenshots into a self-contained HTML report?
- How does Page Object Model improve maintainability?
- How would you add video, trace, and network evidence?
- How would you integrate this suite into GitHub Actions or Jenkins?

## Resume Highlight

> Built a Playwright and Pytest UI regression suite using Page Object Model, isolated browser contexts, automatic failure screenshots, and self-contained HTML reports with embedded visual evidence.
