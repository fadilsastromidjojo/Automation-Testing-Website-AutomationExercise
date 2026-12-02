from locators.locator import locator

class Category:
    def __init__(self, page):
        self.page = page

    def click_button_product(self):
        self.page.locator(locator.button_product).click()

    def click_button_category_women(self):
        self.page.locator(locator.category_women).click()

    def click_button_women_dress(self):
        self.page.locator(locator.women_dress).click()
    
    def click_button_women_tops(self):
        self.page.locator(locator.women_tops).click()
    
    def click_button_women_saree(self):
        self.page.locator(locator.women_saree).click()

    
    def click_button_category_men(self):
        self.page.locator(locator.category_men).click()

    def click_button_men_tshirt(self):
        self.page.locator(locator.men_tshirt).click()
    
    def click_button_men_jeans(self):
        self.page.locator(locator.men_jeans).click()

    def click_button_category_kids(self):
        self.page.locator(locator.category_kids).click()
    
    def click_button_kids_dress(self):
        self.page.locator(locator.kids_dress).click()

    def click_button_kids_tops_tshirt(self):
        self.page.locator(locator.kids_tops_shirt).click()

    def label_product_result(self, label_product):
        return self.page.get_by_text(label_product)