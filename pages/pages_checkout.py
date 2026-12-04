from locators.locator import locator
class Checkout:
    def __init__(self, page):
        self.page = page

    def click_button_product(self):
        self.page.locator(locator.button_product).click()

    def button_add_to_cart(self):
        self.page.locator(locator.add_to_cart).locator("visible=true").first.click()

    def label_success_add_cart(self):
        return self.page.get_by_text(" Added! Your product has been added to cart. View Cart Continue Shopping")
    
    def button_continue_shopping(self):
        self.page.get_by_role(locator.continue_shopping[0],name=locator.continue_shopping[1],exact=locator.continue_shopping[1]).click()

    def button_view_cart(self):
        self.page.locator(locator.view_cart).click()

    def table_cart_info(self):
        self.page.locator(locator.cart_info)

    def button_process_to_checkout(self):
        self.page.get_by_text("Proceed To Checkout").click()

    def button_place_order(self):
        self.page.get_by_role(locator.place_order[0],name=locator.place_order[1],exact=locator.place_order[1]).click()

    def fill_name_card(self, name):
        self.page.locator(locator.input_name_card).fill(name)

    def fill_card_number(self, card_number):
        self.page.locator(locator.input_card_number).fill(card_number)

    def fill_cvc(self, cvc):
        self.page.locator(locator.input_cvc).fill(cvc)

    def fill_expired_month(self, month):
        self.page.locator(locator.input_expired_month).fill(month)

    def fill_expired_year(self, year):
        self.page.locator(locator.input_expired_year).fill(year)
    
    def button_pay_confirm(self):
        self.page.get_by_role(locator.button_pay_confirm[0],name=locator.button_pay_confirm[1],exact=locator.button_pay_confirm[2]).click()

    def label_confirm_payment(self):
        return self.page.get_by_text("Congratulations! Your order has been confirmed!")

    def button_continue_home(self):
        self.page.get_by_role(locator.button_continue[0],name=locator.button_continue[1],exact=locator.button_continue[2]).click()