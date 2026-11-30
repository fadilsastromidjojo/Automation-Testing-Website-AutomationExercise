from locators.locator import locator

class MenuSearch:
    def __init__(self, page):
        self.page = page

    def click_button_product(self):
        self.page.locator(locator.button_product).click()
    
    def click_button_search(self):
        self.page.locator(locator.button_search).click()

    def fill_search_katalog(self, search_data):
        self.page.get_by_placeholder(locator.fill_search).fill(search_data)

    def result_data(self, product_name):
        return self.page.locator(".productinfo p").filter(has_text=product_name)
    
    def result_data_all_product(self):
        return self.page.get_by_role(locator.expected_all_product_label[0], name=locator.expected_all_product_label[1])