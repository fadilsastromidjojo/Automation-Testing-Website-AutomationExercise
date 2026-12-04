from pages.pages_search import MenuSearch
from data.data_product import *
from playwright.sync_api import expect

def test_valid_search_katalog(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.fill_search_katalog(SEARCH_KATALOG["input_valid_katalog"]["keyword"])
    search.click_button_search()
    expect(search.result_data(SEARCH_KATALOG["input_valid_katalog"]["expected_result"])).to_be_visible()

# test case hanya menggunakan huruf case insensitive
def test_valid_search_katalog_case_insensitive(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.fill_search_katalog(SEARCH_KATALOG["input_valid_katalog_case_insensitive"]["keyword"])
    search.click_button_search()
    expect(search.result_data(SEARCH_KATALOG["input_valid_katalog_case_insensitive"]["expected_result"])).to_be_visible()

# test case dengan keyword hanya sebagian
def test_valid_search_katalog_case_partial(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.fill_search_katalog(SEARCH_KATALOG["input_valid_katalog_case_partial"]["keyword"])
    search.click_button_search()

    for expected_product in SEARCH_KATALOG["input_valid_katalog_case_partial"]["expected_result"]:
        expect(search.result_data(expected_product).first).to_be_visible()

# test case input product tidak ada dalam list
def test_search_katalog_case_data_invalid(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.fill_search_katalog(SEARCH_KATALOG["input_katalog_case_invalid_data"]["keyword"])
    search.click_button_search()

# test input data 2 kali secara berurutan
def test_search_katalog_double_input(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.fill_search_katalog(SEARCH_KATALOG["input_katalog_case_double_input"]["keyword_1"])
    search.click_button_search()
    for expected_product in SEARCH_KATALOG["input_katalog_case_double_input"]["expected_result_1"]:
        expect(search.result_data(expected_product).first).to_be_visible()

    search.fill_search_katalog(SEARCH_KATALOG["input_katalog_case_double_input"]["keyword_2"])
    search.click_button_search()
    for expected_product in SEARCH_KATALOG["input_katalog_case_double_input"]["expected_result_2"]:
        expect(search.result_data(expected_product).first).to_be_visible()


# test input data keyword kosong
def test_search_without_keyword(login):
    search = MenuSearch(login)
    search.click_button_product()
    search.click_button_search()
    expect(search.result_data_all_product()).to_be_visible()