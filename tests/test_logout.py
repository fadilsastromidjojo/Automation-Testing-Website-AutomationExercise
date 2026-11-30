from pages.pages_logout import LogoutPage
# from data.data import LOGIN_DATA
from playwright.sync_api import expect

def test_logout(login):
        logout = LogoutPage(login)
        logout.click_button_logout()
        expect(logout.halaman_login()).to_be_visible()