"""
Homepage smoke tests — equivalent of tests/smoke/homepage.spec.ts
"""
import pytest
from pages.home_page import HomePage


@pytest.mark.smoke
class TestHomepageSmoke:

    def test_should_load_the_homepage_successfully(self, home_page: HomePage):
        assert home_page.is_loaded() is True
        title = home_page.get_title()
        assert "BankBazaar" in title
        home_page.take_screenshot("homepage-loaded")

    def test_should_display_the_main_navigation(self, home_page: HomePage):
        nav_count = home_page.nav_links.count()
        assert nav_count > 0

    def test_should_have_correct_page_url(self, home_page: HomePage):
        url = home_page.get_current_url()
        assert "bankbazaar.com" in url

    def test_should_have_a_valid_page_title(self, home_page: HomePage):
        title = home_page.get_title()
        assert len(title) > 0
