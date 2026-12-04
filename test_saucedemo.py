
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def test_valid_login():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        time.sleep(2)

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        time.sleep(1)

        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        time.sleep(1)

        driver.find_element(By.ID, "login-button").click()
        time.sleep(3)

        assert "inventory.html" in driver.current_url

        print("PASS: User logged in successfully!")

        time.sleep(2)

    finally:
        driver.quit()


def test_add_product_to_cart():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        # Step 1: Login
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        time.sleep(3)

        # Step 2: Add product to cart
        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

        time.sleep(2)

        # Step 3: Verify cart badge
        cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")

        assert cart_badge.text == "1"

        print("PASS: Product added to cart successfully!")

        time.sleep(2)

        # Step 4: Open cart
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        time.sleep(3)

        # Step 5: Verify product in cart
        cart_product = driver.find_element(
            By.CLASS_NAME, "inventory_item_name"
        )

        assert cart_product.text == "Sauce Labs Backpack"

        print("PASS: Sauce Labs Backpack is visible in cart!")

        time.sleep(3)

    finally:
        driver.quit()


def test_complete_checkout():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        # Step 1: Login
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        time.sleep(2)

        # Step 2: Add product to cart
        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        time.sleep(2)

        # Step 3: Open cart
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        time.sleep(2)

        # Step 4: Click Checkout
        driver.find_element(By.ID, "checkout").click()

        time.sleep(2)

        # Step 5: Enter customer information
        driver.find_element(By.ID, "first-name").send_keys("Pradeep")
        driver.find_element(By.ID, "last-name").send_keys("Baraik")
        driver.find_element(By.ID, "postal-code").send_keys("110001")

        time.sleep(2)

        # Step 6: Continue
        driver.find_element(By.ID, "continue").click()

        time.sleep(3)

        # Step 7: Verify checkout overview
        assert "checkout-step-two.html" in driver.current_url

        print("PASS: Checkout overview displayed successfully!")

        # Step 8: Finish order
        driver.find_element(By.ID, "finish").click()

        time.sleep(3)

        # Step 9: Verify order confirmation
        confirmation = driver.find_element(
            By.CLASS_NAME, "complete-header"
        )

        assert confirmation.text == "Thank you for your order!"

        print("PASS: Order completed successfully!")

        time.sleep(3)

    finally:
        driver.quit()


def test_checkout_with_empty_cart():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        # Step 1: Login
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        time.sleep(2)

        # Step 2: Open empty cart
        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        time.sleep(2)

        # Step 3: Verify cart is empty
        cart_items = driver.find_elements(
            By.CLASS_NAME, "cart_item"
        )

        assert len(cart_items) == 0

        print("PASS: Shopping cart is empty!")

        # Step 4: Verify checkout behavior
        checkout_button = driver.find_element(By.ID, "checkout")

        assert checkout_button.is_displayed()
        assert checkout_button.is_enabled()

        checkout_button.click()

        time.sleep(2)

        # SauceDemo allows navigation to checkout even with an empty cart.
        # Verify actual behavior instead of assuming checkout is blocked.
        assert "checkout-step-one.html" in driver.current_url

        print("PASS: Empty cart checkout behavior verified!")

        time.sleep(3)

    finally:
        driver.quit()
