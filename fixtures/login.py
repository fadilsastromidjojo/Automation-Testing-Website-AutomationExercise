import pytest
from pages.pages_login import LoginPage
from data.data_login import LOGIN_DATA
from utils.config import URL_PROD
from playwright.sync_api import expect

@pytest.fixture
def login(page):
    login_page = LoginPage(page)
    page.goto(URL_PROD)
    login_page.button_login_signup()
    login_page.fill_email(LOGIN_DATA["valid_user"]["email"])
    login_page.fill_password(LOGIN_DATA["valid_user"]["password"])
    login_page.click_button_login()
    expect(login_page.validate_name(LOGIN_DATA["valid_user"]["label"])).to_be_visible()
    return page