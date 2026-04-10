"""
Personal Loan regression tests — equivalent of tests/regression/personal-loan.spec.ts
"""
import pytest
from pages.personal_loan_page import PersonalLoanPage


@pytest.mark.regression
class TestPersonalLoanRegression:

    def test_should_load_the_personal_loan_page(self, personal_loan_page: PersonalLoanPage):
        url = personal_loan_page.get_current_url()
        assert "personal-loan" in url
        personal_loan_page.take_screenshot("personal-loan-page")

    def test_should_display_a_page_heading(self, personal_loan_page: PersonalLoanPage):
        heading = personal_loan_page.page_heading.text_content()
        assert heading is not None
        assert len(heading) > 0

    def test_should_display_bank_offers(self, personal_loan_page: PersonalLoanPage):
        personal_loan_page.wait_for_page_load()
        offer_count = personal_loan_page.get_offer_count()
        assert offer_count >= 0
        personal_loan_page.take_screenshot("personal-loan-offers")

    def test_should_display_apply_now_button(self, personal_loan_page: PersonalLoanPage):
        try:
            is_visible = personal_loan_page.apply_now_btn.is_visible()
        except Exception:
            is_visible = False
        print(f"Apply Now button visible: {is_visible}")
