from playwright.sync_api import Page, expect


class LoginPage:
    """
    Page Object for SauceDemo login page.
    """

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')
        self.inventory_container = page.locator('[data-test="inventory-container"]')
        self.product_items = page.locator(".inventory_item")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_login_success(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(self.inventory_container).to_be_visible()

    def assert_error_contains(self, expected_text: str):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(expected_text)

    def assert_product_list_visible(self):
        expect(self.product_items.first).to_be_visible()