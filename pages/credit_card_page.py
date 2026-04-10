"""
CreditCardPage — equivalent of pages/CreditCardPage.ts
"""
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class CreditCardPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.page_heading: Locator = page.locator("h1").first
        self.card_offers: Locator = page.locator(
            '[class*="card-offer"], [class*="credit-card-card"], [class*="product-card"]'
        )
        self.filter_section: Locator = page.locator(
            '[class*="filter"], [id*="filter"]'
        ).first
        self.apply_now_btns: Locator = page.locator(
            'button:has-text("Apply Now"), a:has-text("Apply Now")'
        )
        self.compare_btn: Locator = page.locator(
            'button:has-text("Compare"), a:has-text("Compare")'
        ).first
        self.eligibility_btn: Locator = page.locator(
            'button:has-text("Check Eligibility"), a:has-text("Check Eligibility")'
        ).first

    def goto(self) -> None:
        self.navigate("/credit-card.html")
        self.close_popups_if_visible()

    def get_card_count(self) -> int:
        return self.card_offers.count()
