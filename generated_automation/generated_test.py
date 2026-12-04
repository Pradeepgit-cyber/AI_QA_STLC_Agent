
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

    browser = webdriver.Chrome(options=options)
    browser.maximize_window()

    try:
        yield browser

    finally:
        browser.quit()


def test_add_backpack_to_cart(driver):

    wait = WebDriverWait(driver, 10)

    # Step 1: Open SauceDemo
    driver.get("https://www.saucedemo.com/")

    # Step 2: Login
    username_field = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )

    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")

    username_field.send_keys("standard_user")
    password_field.send_keys("secret_sauce")
    login_button.click()

    # Step 3: Verify inventory page
    inventory_container = wait.until(
        EC.visibility_of_element_located((By.ID, "inventory_container"))
    )

    assert inventory_container.is_displayed()

    # Step 4: Add Sauce Labs Backpack to cart
    backpack_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    )

    backpack_button.click()

    # Step 5: Open shopping cart
    cart_link = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
    )

    cart_link.click()

    # Step 6: Verify product in cart
    cart_item = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_item_name")
        )
    )

    assert cart_item.is_displayed()
    assert cart_item.text == "Sauce Labs Backpack"
