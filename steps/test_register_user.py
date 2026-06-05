"""
Step definitions for the feature: User registration on Demoblaze.
Maps Gherkin steps to Python actions using pytest-bdd.
Includes Allure decorators for enriched reporting with screenshots.
"""
import allure
from pytest_bdd import scenarios, given, when, then, parsers

from pages.register_page import RegisterPage

# ── Load all scenarios from the .feature file ────────────────────────────────
scenarios("../features/register_user.feature")


# ── Background ────────────────────────────────────────────────────────────────

@given("I am on the Demoblaze home page")
def navigate_to_demoblaze(register_page: RegisterPage):
    """Navigates to the Demoblaze home page before each scenario."""
    with allure.step("Open Demoblaze home page"):
        register_page.open()


# ── Shared When steps ────────────────────────────────────────────────────────

@allure.feature("User Registration")
@allure.story("Sign up modal interaction")
@allure.severity(allure.severity_level.CRITICAL)
@when("I click on the Sign up button")
def click_signup_nav(register_page: RegisterPage):
    """Clicks the Sign up link in the navigation bar to open the modal."""
    with allure.step("Click on navigation 'Sign up' button"):
        register_page.click_signup_nav_button()


@allure.feature("User Registration")
@allure.story("Sign up modal interaction")
@allure.severity(allure.severity_level.CRITICAL)
@when(parsers.parse('I fill in the registration form with a dynamic lowercase username and password "{password}"'))
def fill_signup_form_dynamic(register_page: RegisterPage, dynamic_username: str, password: str):
    """
    Fills the Sign up form using the session-scoped dynamic username
    (format: afrancescaYYYYMMDDHHmmss) and the given password.
    """
    with allure.step(f"Fill registration form with dynamic username '{dynamic_username}'"):
        allure.attach(
            f"Username : '{dynamic_username}'\nPassword : '{password}'",
            name="Registration credentials (Case 1)",
            attachment_type=allure.attachment_type.TEXT,
        )
        register_page.fill_registration_form(dynamic_username, password)


@allure.feature("User Registration")
@allure.story("Sign up modal interaction")
@allure.severity(allure.severity_level.CRITICAL)
@when(parsers.parse('I fill in the registration form with the same username in uppercase and password "{password}"'))
def fill_signup_form_uppercase(register_page: RegisterPage, dynamic_username: str, password: str):
    """
    Fills the Sign up form reusing the same dynamic username from Case 1,
    but converted to uppercase, to verify that the system rejects it.
    """
    uppercase_username = dynamic_username.upper()
    with allure.step(f"Fill registration form with uppercase username '{uppercase_username}'"):
        allure.attach(
            f"Original username : '{dynamic_username}'\n"
            f"Uppercase username: '{uppercase_username}'\n"
            f"Password          : '{password}'",
            name="Registration credentials (Case 2 - uppercase)",
            attachment_type=allure.attachment_type.TEXT,
        )
        register_page.fill_registration_form(uppercase_username, password)


@allure.feature("User Registration")
@allure.story("Sign up modal interaction")
@allure.severity(allure.severity_level.CRITICAL)
@when("I click the Sign up submit button")
def click_signup_submit(register_page: RegisterPage):
    """Clicks the submit button inside the Sign up modal."""
    with allure.step("Click the Sign up submit button"):
        register_page.click_signup_submit_button()


# ── Scenario 1: Successfully register a new user ─────────────────────────────

@allure.feature("User Registration")
@allure.story("Successful registration with lowercase username")
@allure.severity(allure.severity_level.CRITICAL)
@then(parsers.parse('a success alert with message "{expected_message}" should appear'))
def verify_success_alert(register_page: RegisterPage, expected_message: str):
    """
    Verifies that a browser alert appears with the expected success message.
    This confirms the user was registered successfully.
    """
    with allure.step(f"Verify success alert: '{expected_message}'"):
        actual_message = register_page.handle_alert_and_get_message()

        allure.attach(
            f"Expected : '{expected_message}'\nReceived : '{actual_message}'",
            name="Alert message comparison",
            attachment_type=allure.attachment_type.TEXT,
        )

        assert actual_message is not None, (
            "No alert appeared. Expected a success alert but none was shown."
        )
        assert actual_message == expected_message, (
            f"Alert message mismatch.\n"
            f"  Expected : '{expected_message}'\n"
            f"  Received : '{actual_message}'"
        )


# ── Scenario 2: Registration fails with uppercase username ───────────────────

@allure.feature("User Registration")
@allure.story("Failed registration with uppercase username")
@allure.severity(allure.severity_level.NORMAL)
@then(parsers.parse('the success alert with message "{unexpected_message}" should not appear'))
def verify_no_success_alert(register_page: RegisterPage, unexpected_message: str):
    """
    Verifies that the success alert does NOT appear when the username is uppercase.
    The system should reject the registration or show a different response.
    """
    with allure.step(f"Verify that success alert '{unexpected_message}' does NOT appear"):
        actual_message = register_page.handle_alert_and_get_message()

        allure.attach(
            f"Unexpected message : '{unexpected_message}'\n"
            f"Actual message     : '{actual_message if actual_message else 'No alert appeared'}'",
            name="Alert message check (negative)",
            attachment_type=allure.attachment_type.TEXT,
        )

        assert actual_message != unexpected_message, (
            f"Registration should have failed for uppercase username, "
            f"but success alert '{actual_message}' appeared."
        )
