"""
conftest.py - project root.
- Adds the root directory to sys.path so 'pages' imports work correctly.
- Generates environment.properties and categories.json for the Allure report.
"""
import sys
import os
import json
import platform

# Ensure the project root is in the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Allure results directory
_RESULTS_DIR = os.path.join(os.path.dirname(__file__), "allure-results")


def _write_allure_environment():
    """Writes environment.properties into allure-results."""
    os.makedirs(_RESULTS_DIR, exist_ok=True)
    env_file = os.path.join(_RESULTS_DIR, "environment.properties")
    with open(env_file, "w", encoding="utf-8") as f:
        f.write("Browser=Chromium\n")
        f.write("Browser.Version=125\n")
        f.write("Base.URL=https://www.demoblaze.com\n")
        f.write(f"Python.Version={platform.python_version()}\n")
        f.write(f"OS={platform.system()} {platform.release()}\n")
        f.write("Framework=pytest-bdd + Playwright\n")
        f.write("Allure.Version=2.13.5\n")


def _write_allure_categories():
    """Writes categories.json into allure-results."""
    os.makedirs(_RESULTS_DIR, exist_ok=True)
    categories = [
        {
            "name": "Assertion failures",
            "matchedStatuses": ["failed"],
            "messageRegex": ".*AssertionError.*"
        },
        {
            "name": "Timeout errors",
            "matchedStatuses": ["failed", "broken"],
            "messageRegex": ".*TimeoutError.*"
        },
        {
            "name": "Element not found errors",
            "matchedStatuses": ["broken"],
            "messageRegex": ".*wait_for_selector.*"
        },
        {
            "name": "Passed tests",
            "matchedStatuses": ["passed"]
        }
    ]
    categories_file = os.path.join(_RESULTS_DIR, "categories.json")
    with open(categories_file, "w", encoding="utf-8") as f:
        json.dump(categories, f, ensure_ascii=False, indent=2)


def pytest_sessionstart(session):
    """
    Hook executed at the start of the pytest session,
    after allure-pytest clears the results directory.
    Generates Allure report configuration files.
    """
    _write_allure_environment()
    _write_allure_categories()
