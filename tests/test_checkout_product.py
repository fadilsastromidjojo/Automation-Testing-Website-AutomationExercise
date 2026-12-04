from pages.pages_checkout import Checkout
from data.data_checkout_product import *
from utils.config import *
from playwright.sync_api import expect

def test_checkout_payment_product(login):
    checkout = Checkout(login)
    checkout.click_button_product()
    checkout.button_add_to_cart()
    expect(checkout.label_success_add_cart()).to_be_visible()
    checkout.button_view_cart()
    checkout.button_process_to_checkout()
    checkout.button_place_order()
    checkout.fill_name_card(CARD_INFO["name"])
    checkout.fill_card_number(CARD_INFO["card_no"])
    checkout.fill_cvc(CARD_INFO["cvc"])
    checkout.fill_expired_month(CARD_INFO["expired_month"])
    checkout.fill_expired_year(CARD_INFO["expired_year"])
    checkout.button_pay_confirm()
    expect(checkout.label_confirm_payment()).to_be_visible()
    checkout.button_continue_home()
