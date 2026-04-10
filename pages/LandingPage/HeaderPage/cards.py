from pages.base_page import BasePage

class CardsLocators:
    LNK_CARDS         = ""
    LNK_CREDIT_CARDS  = ""

class CardsPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

    def navigation_to_creditCards(self):
        self.click("id", "CARDS")
        self.page.get_by_role("link", name="Credit Cards").first.click()
