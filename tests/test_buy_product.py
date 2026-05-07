from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time

"""import class"""
from pages.login_page import Login_page
from pages.ingredients_page import Ingredients_page
from pages.adress_page import Adress_page
from pages.cart_page import Cart_page

@pytest.mark.order(1)
def test_buy_product():

    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")  # Отключает часть сообщений GPU/USB
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])  # Отключает "DevTools listening..."
    chrome_options.add_experimental_option("detach", True)
    chrome_options.add_argument("--incognito")

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)

    login = Login_page(driver)
    login.go_to_site()

    search_ingredients = Ingredients_page(driver)
    search_ingredients.click_catalog_button()
    search_ingredients.click_catalog_with_salt_button()
    search_ingredients.click_catalog_direct_salt_button()
    search_ingredients.click_gluten_free_button()
    search_ingredients.click_add_to_cart_salt_button()

    adress = Adress_page(driver)
    adress.create_new_adress()

    time.sleep(7)
    search_ingredients.click_catalog_button()
    search_ingredients.click_catalog_with_bread_button()
    search_ingredients.click_catalog_cruassan_button()
    search_ingredients.click_choose_cruassan_button()

    cart = Cart_page(driver)
    cart.transition_to_cart()

    #driver.quit()