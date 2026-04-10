import pytest
from pages.LandingPage.HeaderPage.cards import CardsPage

@pytest.mark.seo

class TestCards:
        
    def test_should_navigate_to_credit_cards(self, launchUrl):
        cards = CardsPage(launchUrl)
        cards.navigation_to_creditCards()
