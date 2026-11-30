from locators.locator import locator

class LogoutPage:
    def __init__(self, page):
        self.page = page

    def click_button_profile(self):
        self.page.locator(locator.button_profile).click()

    def click_button_logout(self):
        self.page.locator(locator.button_logout).click()

    def halaman_login(self):
        return self.page.get_by_text("Login to your account")
