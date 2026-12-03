from locators.locator import locator

class Brands:
    def __init__(self, page):
        self.page = page

    def click_button_product(self):
        self.page.locator(locator.button_product).click()

    def click_brands_polo(self):
        self.page.locator(locator.polo).click()

    def click_brands_h_and_m(self):
        self.page.locator(locator.h_and_m).click()

    def click_brands_madame(self):
        self.page.locator(locator.madame).click()

    def click_brands_mast_n_harbour(self):
        self.page.locator(locator.mast_n_harbour).click()
    
    def click_brands_babyhug(self):
        self.page.locator(locator.babyhug).click()

    def click_brands_allen_solly(self):
        self.page.locator(locator.allen_solly).click()

    def click_brands_kookie_kids(self):
        self.page.locator(locator.kookie_kids).click()

    def click_brands_biba(self):
        self.page.locator(locator.biba).click()

    def label_brand_result(self, label_brands):
        return self.page.get_by_text(label_brands)