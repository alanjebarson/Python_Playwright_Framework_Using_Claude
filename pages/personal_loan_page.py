"""
PersonalLoanPage — equivalent of pages/PersonalLoanPage.ts
"""
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class PersonalLoanPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.page_heading: Locator = page.locator("h1").first
        self.eligibility_check_btn: Locator = page.locator(
            'button:has-text("Check Eligibility"), a:has-text("Check Eligibility")'
        ).first
        self.loan_amount_input: Locator = page.locator(
            'input[placeholder*="loan amount" i], input[name*="amount" i]'
        ).first
        self.tenure_input: Locator = page.locator(
            'input[placeholder*="tenure" i], input[name*="tenure" i]'
        ).first
        self.apply_now_btn: Locator = page.locator(
            'button:has-text("Apply Now"), a:has-text("Apply Now")'
        ).first
        self.emi_calculator_section: Locator = page.locator(
            '[class*="emi-calculator"], [id*="emi"]'
        ).first
        self.bank_offer_cards: Locator = page.locator(
            '[class*="offer-card"], [class*="bank-card"], [class*="product-card"]'
        )

    def goto(self) -> None:
        self.navigate("/personal-loan.html")
        self.close_popups_if_visible()

    def get_offer_count(self) -> int:
        return self.bank_offer_cards.count()
