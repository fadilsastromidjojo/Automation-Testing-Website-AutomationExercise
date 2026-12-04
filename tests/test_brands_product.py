from pages.pages_brands import Brands
from data.data_product import *
from playwright.sync_api import expect

def test_brand_product(login):
    brands = Brands(login)
    brands.click_button_product()
    brands.click_brands_polo()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["polo"])).to_be_visible
    brands.click_brands_h_and_m()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["h&m"])).to_be_visible
    brands.click_brands_madame()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["madame"])).to_be_visible
    brands.click_brands_mast_n_harbour()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["mast_harbour"])).to_be_visible
    brands.click_brands_babyhug()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["babyhug"])).to_be_visible
    brands.click_brands_allen_solly()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["allen_solly"])).to_be_visible
    brands.click_brands_kookie_kids()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["kookie_kids"])).to_be_visible
    brands.click_brands_biba()
    expect(brands.label_brand_result(BRAND_PRODUCTS["label_brand"]["biba"])).to_be_visible
    