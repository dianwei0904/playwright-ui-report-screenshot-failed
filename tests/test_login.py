import pytest

from pages.login_page import LoginPage


def test_login_success_with_valid_user(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    login_page.assert_login_success()


def test_login_failed_with_wrong_password(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "wrong_password")

    login_page.assert_error_contains(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_login_failed_with_empty_username(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("", "secret_sauce")

    login_page.assert_error_contains("Epic sadface: Username is required")


def test_product_list_visible_after_login(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    login_page.assert_product_list_visible()


@pytest.mark.failed_demo
def test_failed_screenshot_demo(page):
    """
    This test is intentionally failed to demonstrate screenshot capture in the HTML report.
    """
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "wrong_password")

    login_page.assert_login_success()