"""
pytest-bdd + Playwright configuration.
Defines shared fixtures for all step definition files.
Includes automatic screenshot capture on test failures for Allure evidence.
"""
import allure
import pytest
from datetime import datetime
from playwright.sync_api import sync_playwright

from pages.register_page import RegisterPage


# ── Dynamic username fixture (shared across the session) ─────────────────────

@pytest.fixture(scope="session")
def dynamic_username():
    """
    Generates a unique lowercase username once per session using
    date + time (HHmmss) to avoid collisions on repeated runs.
    Example: afrancesca20260604153042
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"afrancesca{timestamp}"


# ── Playwright Fixtures ───────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def browser_instance():
    """Launches the browser once per test session."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=400)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_instance):
    """
    Creates a new browser context and page for each scenario.
    Automatically captures a screenshot if the test fails.
    """
    context = browser_instance.new_context(
        viewport={"width": 1280, "height": 720},
        locale="en-GB",
    )
    page = context.new_page()

    yield page

    # ── Automatic screenshot on failure ──────────────────────────────────
    if hasattr(page, "_playwright") is False:
        try:
            screenshot = page.screenshot(full_page=True)
            allure.attach(
                screenshot,
                name="Final scenario screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass

    context.close()


@pytest.fixture(scope="function")
def register_page(page):
    """Fixture that exposes RegisterPage using the shared browser page."""
    return RegisterPage(page)


# ── Hook: automatic screenshot on any test failure ───────────────────────────

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    pytest hook that intercepts each test result.
    If the test failed, attaches a screenshot to Allure.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page_fixture = item.funcargs.get("page")
        if page_fixture is not None:
            try:
                screenshot = page_fixture.screenshot(full_page=True)
                allure.attach(
                    screenshot,
                    name="❌ Screenshot on failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass
