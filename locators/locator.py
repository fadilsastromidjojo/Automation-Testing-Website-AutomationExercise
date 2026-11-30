class locator:
    button_login_signup = ("link", "Signup / Login")
    input_email = '[data-qa="login-email"]'
    input_password = '[data-qa="login-password"]'
    button_login = ("button", "Login", True)
    expected_login_label = ("get_by_text")
    expected_all_product_label = ("heading", "All Products")
    button_logout = 'a[href="/logout"]'

    #Menu Search
    button_product = 'a[href="/products"]'
    fill_search = ("Search Product")
    button_search = ("#submit_search")
    result_data = "get_by_text"
    