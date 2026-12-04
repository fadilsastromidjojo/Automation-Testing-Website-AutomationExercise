from pages.pages_login import LoginPage
from data.data_login import LOGIN_DATA
from utils.config import *
from playwright.sync_api import expect

def test_login_using_valid_data(page):
        login_page = LoginPage(page)
        page.goto(URL_PROD)
        login_page.button_login_signup()
        login_page.fill_email(LOGIN_DATA["valid_user"]["email"])
        login_page.fill_password(LOGIN_DATA["valid_user"]["password"])
        login_page.click_button_login()
        expect(login_page.validate_name(LOGIN_DATA["valid_user"]["label"])).to_be_visible()

def test_login_using_valid_email_and_invalid_password(page):
        login_page = LoginPage(page)
        page.goto(URL_PROD)
        login_page.button_login_signup()
        login_page.fill_email(LOGIN_DATA["invalid_password"]["email"])
        login_page.fill_password(LOGIN_DATA["invalid_password"]["password"])
        login_page.click_button_login()
        expect(login_page.error_message()).to_be_visible()

def test_login_using_invalid_email_and_valid_password(page):
        login_page = LoginPage(page)
        page.goto(URL_PROD)
        login_page.button_login_signup()
        login_page.fill_email(LOGIN_DATA["invalid_email"]["email"])
        login_page.fill_password(LOGIN_DATA["invalid_email"]["password"])
        login_page.click_button_login()
        expect(login_page.error_message()).to_be_visible()

def test_login_using_invalid_email_and_password(page):
        login_page = LoginPage(page)
        page.goto(URL_PROD)
        login_page.button_login_signup()
        login_page.fill_email(LOGIN_DATA["invalid_email_and_password"]["email"])
        login_page.fill_password(LOGIN_DATA["invalid_email_and_password"]["password"])
        login_page.click_button_login()
        expect(login_page.error_message()).to_be_visible()
