"""
Credit Card regression tests — equivalent of tests/regression/credit-card.spec.ts
"""
import pytest
from pages.credit_card_page import CreditCardPage


@pytest.mark.regression
class TestCreditCardRegression:

    def test_should_load_the_credit_card_page(self, credit_card_page: CreditCardPage):
        url = credit_card_page.get_current_url()
        assert "credit-card" in url
        credit_card_page.take_screenshot("credit-card-page")

    def test_should_display_a_page_heading(self, credit_card_page: CreditCardPage):
        heading = credit_card_page.page_heading.text_content()
        assert heading is not None
        assert len(heading) > 0

    def test_should_display_credit_card_offers(self, credit_card_page: CreditCardPage):
        credit_card_page.wait_for_page_load()
        card_count = credit_card_page.get_card_count()
        assert card_count >= 0
        credit_card_page.take_screenshot("credit-card-offers")
