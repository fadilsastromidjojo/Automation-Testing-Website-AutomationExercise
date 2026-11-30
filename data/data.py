LOGIN_DATA = {
    "valid_user": {
        "label": "Logged in as Fadil",
        "email": "fadilsastromidjojo1@gmail.com",
        "password": "cobacoba123"
    },
    "invalid_email": {
        "email": "fadilsastromidjojo123@gmail.com",
        "password": "cobacoba123"
    },
    "invalid_password": {
        "email": "fadilsastromidjojo1@gmail.com",
        "password": "nusacode123"
    },
    "invalid_email_and_password": {
        "email": "cobacoba@gmail.com",
        "password": "nusacode123"
    }
}

SEARCH_KATALOG = {
    "input_valid_katalog": {
        "keyword": "summer white top",
        "expected_result": "Summer White Top"
    },

    "input_valid_katalog_case_insensitive": {
        "keyword": "SUMMER WHITE TOP",
        "expected_result": "Summer White Top"
    },

    "input_valid_katalog_case_partial": {
        "keyword": "jeans",
        "expected_result": [
            "Soft Stretch Jeans",
            "Regular Fit Straight Jeans",
            "Grunt Blue Slim Fit Jeans"
        ]
    },

    "input_katalog_case_invalid_data": {
        "keyword": "Baju Renang"
    },

    "input_katalog_case_double_input": {
        "keyword_1": "Sleeves",
        "expected_result_1": ["Full Sleeves Top Cherry - Pink", "Sleeves Printed Top - White", "Half Sleeves Top Schiffli Detailing - Pink", "Sleeves Top and Short - Blue & Pink"],
        "keyword_2": "jeans",
        "expected_result_2": ["Soft Stretch Jeans","Regular Fit Straight Jeans","Grunt Blue Slim Fit Jeans"]
    },
}