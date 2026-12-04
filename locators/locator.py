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

    #Menu brand product
    polo = 'a[href="/brand_products/Polo"]'
    h_and_m = 'a[href="/brand_products/H&M"]'
    madame = 'a[href="/brand_products/Madame"]'
    mast_n_harbour = 'a[href="/brand_products/Mast & Harbour"]'
    babyhug = 'a[href="/brand_products/Babyhug"]'
    allen_solly = 'a[href="/brand_products/Allen Solly Junior"]'
    kookie_kids = 'a[href="/brand_products/Kookie Kids"]'
    biba = 'a[href="/brand_products/Biba"]'
    label_brands = "get_by_text"

    #product checkout payment
    add_to_cart = 'a.btn.btn-default.add-to-cart[data-product-id="1"]'
    add_to_cart_success = "get_by_text"
    continue_shopping = ("button", "Continue Shopping", True)
    view_cart = 'a[href="/view_cart"]:has-text("View Cart")'
    cart_info = ("#cart_info")
    process_to_checkout = "get_by_text"
    place_order = ("link", "Place Order", True)
    payment_form = "#payment-form"
    input_name_card = '[data-qa="name-on-card"]'
    input_card_number = '[data-qa="card-number"]'
    input_cvc = '[data-qa="cvc"]'
    input_expired_month = '[data-qa="expiry-month"]'
    input_expired_year = '[data-qa="expiry-year"]'
    button_pay_confirm = ("button", "Pay and Confirm Order", True)
    label_confirm_payment = "get_by_text"
    button_continue = ("link", "Continue", True)

    