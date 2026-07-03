import base64
import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():
    """
    Create a Chromium browser instance for the whole test session.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """
    Create a new browser page for each test case.
    """
    context = browser.new_context(
        viewport={"width": 1280, "height": 720}
    )
    page = context.new_page()
    yield page
    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot when a test case fails.
    Save the screenshot file and embed it into pytest-html report.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page is not None:
            os.makedirs("reports/screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"reports/screenshots/{item.name}_{timestamp}.png"

            page.screenshot(path=screenshot_path, full_page=True)

            try:
                import pytest_html

                with open(screenshot_path, "rb") as image_file:
                    encoded_image = base64.b64encode(image_file.read()).decode("utf-8")

                extra = getattr(report, "extras", [])
                extra.append(pytest_html.extras.png(encoded_image))
                report.extras = extra

            except Exception:
                # Screenshot file is still saved even if embedding into report fails.
                pass