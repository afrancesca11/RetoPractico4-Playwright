"""
Page Object for the registration modal on demoblaze.com.
Handles all interactions with the Sign up modal dialog.
"""
import allure
from typing import Optional
from .base_page import BasePage


class RegisterPage(BasePage):
    """
    Represents the Sign Up modal on the Demoblaze home page.
    URL: https://www.demoblaze.com/index.html
    """

    # ── Selectors ────────────────────────────────────────────────────────────
    HOME_URL          = "https://www.demoblaze.com/index.html"

    # XPath selectors as provided in the requirements
    SIGNUP_NAV_BUTTON = "//*[@id='signin2']"
    SIGNUP_SUBMIT_BTN = "//*[@id='signInModal']/div/div/div[3]/button[2]"

    # CSS selectors for form fields inside the modal
    USERNAME_FIELD    = "#sign-username"
    PASSWORD_FIELD    = "#sign-password"
    SIGNUP_MODAL      = "#signInModal"

    def __init__(self, page):
        super().__init__(page)

    # ── Actions ──────────────────────────────────────────────────────────────

    def open(self):
        """Navigates to the Demoblaze home page."""
        with allure.step(f"Navigate to Demoblaze home: {self.HOME_URL}"):
            self.navigate_to(self.HOME_URL)
            self.page.wait_for_load_state("networkidle")
            self.take_screenshot("Demoblaze home page loaded")

    def click_signup_nav_button(self):
        """Clicks the 'Sign up' link in the navigation bar to open the modal."""
        with allure.step("Click 'Sign up' button in the navigation bar"):
            self.take_screenshot("Before clicking Sign up")
            self.page.locator(f"xpath={self.SIGNUP_NAV_BUTTON}").click()
            # Wait for the modal to become visible
            self.page.wait_for_selector(self.SIGNUP_MODAL, state="visible", timeout=8000)
            self.take_screenshot("Sign up modal opened")

    def fill_registration_form(self, username: str, password: str):
        """
        Fills in the username and password fields inside the Sign up modal.

        Args:
            username: The username to register.
            password: The password for the new account.
        """
        with allure.step(f"Fill registration form — username: '{username}'"):
            self.page.wait_for_selector(self.USERNAME_FIELD, state="visible", timeout=8000)
            self.page.locator(self.USERNAME_FIELD).fill(username)
            self.page.locator(self.PASSWORD_FIELD).fill(password)
            allure.attach(
                f"Username : {username}\nPassword : {'*' * len(password)}",
                name="Registration form data",
                attachment_type=allure.attachment_type.TEXT,
            )
            self.take_screenshot("Registration form filled")

    def click_signup_submit_button(self):
        """Clicks the submit button inside the Sign up modal."""
        with allure.step("Click 'Sign up' submit button inside the modal"):
            self.take_screenshot("Before clicking Sign up submit")
            self.page.locator(f"xpath={self.SIGNUP_SUBMIT_BTN}").click()

    def handle_alert_and_get_message(self, timeout: int = 6000) -> Optional[str]:
        """
        Waits for a browser alert dialog, accepts it, and returns its message.
        Returns None if no alert appears within the timeout.

        Args:
            timeout: Maximum milliseconds to wait for the alert.

        Returns:
            The alert message text, or None if no alert appeared.
        """
        with allure.step("Wait for browser alert and capture its message"):
            alert_message_holder: list[str] = []

            def on_dialog(dialog):
                alert_message_holder.append(dialog.message)
                dialog.accept()

            self.page.on("dialog", on_dialog)

            # Give the page time to trigger the alert after the click
            self.page.wait_for_timeout(timeout)

            # Remove the listener to avoid side effects in subsequent steps
            self.page.remove_listener("dialog", on_dialog)

            message = alert_message_holder[0] if alert_message_holder else None

            allure.attach(
                f"Alert message received: '{message}'" if message
                else "No alert appeared within the timeout.",
                name="Alert dialog result",
                attachment_type=allure.attachment_type.TEXT,
            )
            self.take_screenshot("After alert handling")
            return message
