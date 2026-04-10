# BankBazaar QA Automation Project

## Project Overview
Playwright Python QA automation for BankBazaar (https://www.bankbazaar.com)
Uses Page Object Model (POM) with pytest markers for smoke, regression, and e2e suites.

## Tech Stack
- Test Framework: pytest + pytest-playwright
- Language: Python 3.10+
- Pattern: Page Object Model
- Reporter: pytest-html (reports/html/) + pytest-json-report (reports/json/)

## Project Structure
bankbazaar-qa-python/
├── tests/
│   ├── smoke/              # @pytest.mark.smoke tests
│   ├── regression/         # @pytest.mark.regression tests
│   └── e2e/                # @pytest.mark.e2e tests
├── pages/                  # Page Object classes
│   ├── base_page.py        # Shared page methods
│   ├── home_page.py
│   ├── personal_loan_page.py
│   └── credit_card_page.py
├── utils/                  # Helper functions
│   └── helpers.py
├── conftest.py             # Fixtures + browser config
├── pyproject.toml          # pytest settings + markers
└── requirements.txt

## Common Commands
```bash
pip install -r requirements.txt          # Install dependencies
playwright install                       # Install browsers
pytest                                   # Run all tests
pytest -m smoke                          # Smoke tests only
pytest -m regression                     # Regression tests only
pytest -m e2e                            # E2E tests only
pytest --headed                          # Visible browser
pytest --browser firefox                 # Firefox
pytest --browser-channel chrome          # Chrome channel
pytest -s -v                             # Verbose with print output
pytest --co -q                           # List tests without running
```

## Tester Info
- Name: Alan Jebarson
- Company: BankBazaar
- Email: alan.jebarson@bankbazaar.com

## Test Data
- HScore user: [add your test credentials]
- LScore user: [add your test credentials]
- NoScore user: [add your test credentials]

## Campaign ID Format
- LScore:  CROSS_SELL_CREDIT_STRONG_UPSELL_CT_DASHBOARD_*_LSCORE_Original_Campaign_id
- HScore:  CROSS_SELL_CREDIT_STRONG_UPSELL_CT_DASHBOARD_*_HSCORE_Original_Campaign_id
- NoScore: CROSS_SELL_CREDIT_STRONG_UPSELL_CT_DASHBOARD_*_NOSCORE_Original_Campaign_id

## Naming Convention for Test Files
- test_splash_screen.py
- test_payment_flow.py
- test_campaign_id.py
- test_view_all.py
- test_learn_more.py
- test_graphs.py
- test_expert_tips.py
- test_regression.py

## Selector Rules
- Prefer: get_by_role → get_by_label → get_by_text → CSS/attribute selectors
- Never use XPath or positional nth-child selectors as primary
- Always use .first when a locator may match multiple elements

## Timeout Rules
- Default action timeout: 15000ms (set in conftest.py browser_context_args)
- Use wait_for_load_state("domcontentloaded") after navigation
- Use wait_for_network_idle() from utils/helpers.py for heavy pages

## Pop-up Rules
- All page goto() methods must call close_popups_if_visible() after loading

## Test Structure Rules
- All tests must be in a class with correct @pytest.mark decorator
- Test method names must start with test_should_
- Use page object fixtures from conftest.py
- Call take_screenshot("descriptive-name") at key assertions

## Page Object Rules
- All page objects extend BasePage
- Locators declared as instance attributes in __init__
- Page navigation goes in goto()
- No assert statements inside Page Object classes — only in test files

## New Page Checklist
1. Create pages/new_page.py extending BasePage
2. Add fixture in conftest.py
3. Create tests/regression/test_new_page.py with @pytest.mark.regression
4. Add smoke test in tests/smoke/ if it is a critical page

## When I give you codegen recorded code
1. Clean up the code properly
2. Convert from TypeScript to Python if needed
3. Add proper test name from my TC description
4. Add assertions for each step
5. Add take_screenshot() at key assertions
6. Add close_popups_if_visible() after navigation
7. Save in correct tests/ folder following naming convention
8. DO NOT run automatically
9. Show me the code first and wait for my command

## When I say "run [filename]"
1. Run only that specific file
2. Show me the full output
3. If it fails, show me the error clearly
4. Wait for my approval before fixing
5. DO NOT auto fix without asking me

## When I say "fix and run"
1. Fix the error
2. Rerun the same test
3. Show me exactly what you changed and why
4. Wait for next instruction

## When I say "run smoke"
- Run: pytest -m smoke --headed -s -v

## When I say "run regression"
- Run: pytest -m regression --headed -s -v

## When I say "run all tests"
1. Run: pytest -s -v
2. Show pass/fail count
3. List failed tests with error summary
4. Wait for my instruction before fixing anything

## When I say "generate report"
1. Run: pytest --html=reports/html/report.html
2. Save screenshots in screenshots/YYYY-MM-DD/
3. Update reports/summary.md with results

## Important Rules — Always Follow
- NEVER auto run tests
- NEVER auto fix without my approval
- ALWAYS wait for my command after creating a file
- ALWAYS show me the code before saving
- ALWAYS tell me which file was created and where
- ALWAYS follow Page Object Model pattern
- ALWAYS extend BasePage for new page objects
- NEVER put assert statements inside page object classes