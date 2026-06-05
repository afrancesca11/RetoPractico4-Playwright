# Playwright — Trabajo Final

Automated test suite for user registration on [Demoblaze](https://www.demoblaze.com/index.html).

**Pattern:** POM (Page Object Model) + BDD (Behavior-Driven Development)  
**Stack:** Python 3.9 · Playwright · pytest-bdd · Allure

---

## Project structure

```
Playwright-Trabajo final/
│
├── features/
│   └── register_user.feature       # Test scenarios written in Gherkin (Given/When/Then)
│
├── pages/
│   ├── base_page.py                # Common methods: navigation, screenshots, waits
│   └── register_page.py            # Page Object for the Sign Up modal on Demoblaze
│
├── steps/
│   ├── conftest.py                 # Browser fixtures and automatic failure screenshots
│   └── test_register_user.py       # Step definitions mapping Gherkin to Python
│
├── allure-results/                 # Generated screenshots and JSON results (git-ignored)
├── conftest.py                     # Root: sys.path setup + Allure environment config
├── pytest.ini                      # pytest and pytest-bdd configuration
├── requirements.txt                # Python dependencies
├── .gitignore
└── README.md
```

---

## Test scenarios

### Scenario 1 — Successful registration (lowercase username)

| Step   | Action |
|--------|--------|
| Given  | User is on the Demoblaze home page |
| When   | Clicks "Sign up" in the navigation bar |
| And    | Fills username `afrancesca20260604` and password `testpassword123456` |
| And    | Clicks the Sign up submit button |
| Then   | A browser alert with `"Sign up successful."` must appear |

### Scenario 2 — Failed registration (uppercase username)

| Step   | Action |
|--------|--------|
| Given  | User is on the Demoblaze home page |
| When   | Clicks "Sign up" in the navigation bar |
| And    | Fills username `AFRANCESCA20260604` and password `testpassword123456` |
| And    | Clicks the Sign up submit button |
| Then   | The success alert `"Sign up successful."` must **NOT** appear |

---

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright browsers

```bash
playwright install chromium
```

---

## Running the tests

```bash
# Run all tests
pytest -v

# Run only the registration tests
pytest -v -k "register"

# Run a specific scenario by name
pytest -v -k "lowercase username"
pytest -v -k "uppercase username"

# Run and generate Allure results
pytest -v --alluredir=allure-results --clean-alluredir
```

---

## Viewing the Allure report

```bash
# Open the interactive report in your browser
allure serve allure-results
```

The report includes:
- Step-by-step execution log
- Screenshots before and after each action
- Alert message captured and compared
- Automatic failure screenshot when a test fails

---

## How it works

```
features/*.feature          →  Gherkin scenarios (what to test)
        ↓
steps/test_register_user.py →  Step definitions (when to act)
        ↓
pages/register_page.py      →  Page Object (how to interact with the browser)
        ↓
allure-results/             →  Evidence: screenshots + JSON results
        ↓
allure serve                →  Visual report in the browser
```

---

## Key implementation details

- **XPath selectors** are used as specified for the Sign up button (`//*[@id='signin2']`)
  and the submit button inside the modal (`//*[@id='signInModal']/div/div/div[3]/button[2]`).
- **Alert handling** uses Playwright's `dialog` event listener to capture the browser alert
  message before it disappears, then accepts it automatically.
- **Shared steps** — the three `When` steps are reused across both scenarios by pytest-bdd.
- **Allure evidence** — every action takes a screenshot attached to the report step.
