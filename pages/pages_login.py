from locators.locator import locator
class LoginPage:
    def __init__(self, page):
        self.page = page

    def button_login_signup(self):
        self.page.get_by_role(locator.button_login_signup[0],name=locator.button_login_signup[1]).click()

    def fill_email(self,email):
        self.page.locator(locator.input_email).fill(email)

    def fill_password(self,password):
        self.page.locator(locator.input_password).fill(password)

    def click_button_login(self):
        self.page.get_by_role(locator.button_login[0],name=locator.button_login[1],exact=locator.button_login[2]).click()

    def validate_name(self, expected_label):
        return self.page.get_by_text(expected_label)
    
    def error_message(self):
        return self.page.get_by_text("Your email or password is incorrect!")