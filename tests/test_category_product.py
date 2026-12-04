from pages.pages_category import Category
from data.data_product import *
from playwright.sync_api import expect

def test_category_women_dress(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_women()
    category_women.click_button_women_dress()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_women"]["dress"])).to_be_visible

def test_category_women_tops(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_women()
    category_women.click_button_women_tops()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_women"]["tops"])).to_be_visible

def test_category_women_saree(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_women()
    category_women.click_button_women_saree()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_women"]["saree"])).to_be_visible

def test_category_men_tshirt(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_men()
    category_women.click_button_men_tshirt()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_men"]["tshirt"])).to_be_visible

def test_category_men_jeans(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_men()
    category_women.click_button_men_jeans()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_men"]["jeans"])).to_be_visible

def test_category_kids_dress(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_kids()
    category_women.click_button_kids_dress()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_kids"]["dress"])).to_be_visible

def test_category_kids_tops_tshirt(login):
    category_women = Category(login)
    category_women.click_button_product()
    category_women.click_button_category_kids()
    category_women.click_button_kids_tops_tshirt()
    expect(category_women.label_product_result(CATEGORY_PRODUCT["label_category_kids"]["tops & tshirt"])).to_be_visible