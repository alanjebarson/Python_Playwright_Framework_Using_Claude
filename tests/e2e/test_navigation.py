"""
Navigation end-to-end tests — equivalent of tests/e2e/navigation.spec.ts
"""
import pytest
from playwright.sync_api import Page
from pages.home_page import HomePage


@pytest.mark.e2e
class TestNavigation:

    def test_should_navigate_from_homepage_to_personal_loan_page(self, page: Page):
        home_page = HomePage(page)
        home_page.goto()

        home_page.click_loan_menu()

        assert "personal-loan" in home_page.get_current_url()
        home_page.take_screenshot("nav-to-personal-loan")

    def test_should_navigate_from_homepage_to_credit_card_page(self, page: Page):
        home_page = HomePage(page)
        home_page.goto()

        home_page.click_credit_card_menu()

        assert "credit-card" in home_page.get_current_url()
        home_page.take_screenshot("nav-to-credit-card")

    def test_should_have_working_navigation_links(self, page: Page):
        home_page = HomePage(page)
        home_page.goto()

        nav_count = home_page.nav_links.count()
        assert nav_count > 3
