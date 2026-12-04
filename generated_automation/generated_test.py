import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option(
        "prefs",
        {
            "profile.password_manager_leak_detection": False
        }
    )
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def login_user(driver):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)
    
    username_field = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")
    
    username_field.send_keys("standard_user")
    password_field.send_keys("secret_sauce")
    login_button.click()
    
    wait.until(EC.url_contains("/inventory.html"))


def test_tc_pos_001(driver):
    login_user(driver)
    wait = WebDriverWait(driver, 10)
    
    # Test Step 1: Navigate to a product detail or listing page (already on inventory page)
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack")))
    
    # Test Step 2: Select the option to add the product to the shopping cart
    add_to_cart_btn.click()
    
    # Test Step 3: Navigate to the shopping cart view
    cart_icon = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    cart_icon.click()
    
    # Expected Result: The product is successfully added and displayed in the user's shopping cart
    wait.until(
        EC.text_to_be_present_in_element(
            (By.CLASS_NAME, "inventory_item_name"),
            "Sauce Labs Backpack"
        )
    )

    cart_item = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert cart_item.text == "Sauce Labs Backpack"

def test_tc_pos_003(driver):
    login_user(driver)
    wait = WebDriverWait(driver, 10)
    
    # Precondition: Add at least one product to cart
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack")))
    add_to_cart_btn.click()
    
    # Test Step 1: Navigate to the shopping cart
    cart_icon = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    cart_icon.click()
    
    # Test Step 2: Select the "Proceed to Checkout" option
    checkout_btn = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
    checkout_btn.click()
    
    # Expected Result: The system allows the user to leave the cart and transition to the checkout process
    wait.until(EC.url_contains("/checkout-step-one.html"))
    assert "checkout-step-one" in driver.current_url, f"Failed to transition to checkout. Current URL: {driver.current_url}"


def test_tc_be_001(driver):
    login_user(driver)
    wait = WebDriverWait(driver, 10)
    
    # Precondition: Exactly one product is in the shopping cart
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack")))
    add_to_cart_btn.click()
    
    # Test Step 1: Navigate to the shopping cart
    cart_icon = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    cart_icon.click()
    
    # Verify exactly one item is in cart
    cart_items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item")))
    assert len(cart_items) == 1, f"Expected exactly 1 item in cart, but found {len(cart_items)}"
    
    # Test Step 2: Select the "Proceed to Checkout" option
    checkout_btn = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
    checkout_btn.click()
    
    # Expected Result: The system successfully allows the user to proceed to checkout
    wait.until(EC.url_contains("/checkout-step-one.html"))
    assert "checkout-step-one" in driver.current_url, f"Failed to proceed to checkout. Current URL: {driver.current_url}"