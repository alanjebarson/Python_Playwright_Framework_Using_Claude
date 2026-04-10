"""
Global pytest configuration — equivalent of playwright.config.ts + fixtures/base.fixture.ts
"""
import pytest
from playwright.sync_api import Page


# ---------------------------------------------------------------------------
# Browser / context configuration (mirrors playwright.config.ts `use` block)
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "locale": "en-IN",
        "timezone_id": "Asia/Kolkata",
        "ignore_https_errors": True,
        "base_url": "https://www.bankbazaar.com",
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False,
    }


# ---------------------------------------------------------------------------
# Page object fixtures (mirrors fixtures/base.fixture.ts)
# ---------------------------------------------------------------------------

@pytest.fixture
def launchUrl(page: Page) -> Page:
    page.goto("https://www.bankbazaar.com")
    page.wait_for_load_state("domcontentloaded")
    return page
