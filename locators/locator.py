class locator:
    button_login_signup = ("link", "Signup / Login")
    input_email = '[data-qa="login-email"]'
    input_password = '[data-qa="login-password"]'
    button_login = ("button", "Login", True)
    expected_login_label = ("get_by_text")
    expected_all_product_label = ("heading", "All Products")
    button_logout = 'a[href="/logout"]'

    #Menu Search product
    button_product = 'a[href="/products"]'
    fill_search = ("Search Product")
    button_search = ("#submit_search")
    result_data = "get_by_text"


    #Menu Category product
    category_women = '.panel-title a[href="#Women"]'
    women_dress = 'a[href="/category_products/1"]'
    women_tops = 'a[href="/category_products/2"]'
    women_saree = 'a[href="/category_products/7"]'
    category_men = '.panel-title a[href="#Men"]'
    men_tshirt = 'a[href="/category_products/3"]'
    men_jeans = 'a[href="/category_products/6"]'
    category_kids = '.panel-title a[href="#Kids"]'
    kids_dress = 'a[href="/category_products/4"]'
    kids_tops_shirt = 'a[href="/category_products/5"]'
    label_product = "get_by_text"
    