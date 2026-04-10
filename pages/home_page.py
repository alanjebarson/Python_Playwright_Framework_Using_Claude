"""
HomePage — equivalent of pages/HomePage.ts
"""
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.search_input: Locator = page.locator('input[placeholder*="Search" i]').first
        self.nav_links: Locator = page.locator("nav a")
        self.loan_menu: Locator = page.locator(
            'a[href*="personal-loan"], a:has-text("Personal Loan")'
        ).first
        self.credit_card_menu: Locator = page.locator(
            'a[href*="credit-card"], a:has-text("Credit Card")'
        ).first
        self.insurance_menu: Locator = page.locator(
            'a[href*="insurance"], a:has-text("Insurance")'
        ).first
        self.fd_menu: Locator = page.locator(
            'a[href*="fixed-deposit"], a:has-text("Fixed Deposit")'
        ).first
        self.login_button: Locator = page.locator(
            'a:has-text("Login"), button:has-text("Login")'
        ).first
        self.hero_section: Locator = page.locator(
            '[class*="hero"], [class*="banner"], main'
        ).first

    def goto(self) -> None:
        self.navigate("/")
        self.close_popups_if_visible()

    def click_loan_menu(self) -> None:
        self.loan_menu.click()
        self.wait_for_page_load()

    def click_credit_card_menu(self) -> None:
        self.credit_card_menu.click()
        self.wait_for_page_load()

    def click_insurance_menu(self) -> None:
        self.insurance_menu.click()
        self.wait_for_page_load()

    def is_loaded(self) -> bool:
        self.page.wait_for_load_state("domcontentloaded")
        return "bankbazaar.com" in self.page.url
