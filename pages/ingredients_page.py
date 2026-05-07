from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import Base
import time

class Ingredients_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators

    catalog_button = "//div[@class='VV_Button__Text' and contains(text(), 'Каталог')]"

    catalog_with_salt_button = "//span[contains(@class, 'VVCatalog2020Menu') and contains(., 'Масла, соусы, специи, сахар') and contains(@class, 'text')]"

    catalog_direct_salt = "//a[contains(@class, 'VVCatalog2020Submenu')]/span[contains(text(), 'Соль')]"

    gluten_free_button = "//input[@id='FILTER4_198']"

    add_to_cart_salt_button = "(//span[@class='CartButton__inner'])[1]"

    catalog_with_bread_button = "//span[contains(@class, 'VVCatalog2020Menu') and contains(., 'Хлеб')]"

    cruassan_button = '//a[@href="/goods/khleb-i-vypechka/kruassany/"]'

    choose_cruassan_button = '//button[@data-product-id="26199"]'

    # Getters
    def get_catalog_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.catalog_button)))

    def get_catalog_with_salt_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.catalog_with_salt_button)))

    def get_catalog_direct_salt_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.catalog_direct_salt)))

    def get_gluten_free_button(self):
        return WebDriverWait(self.driver, 15).until(EC.presence_of_element_located((By.XPATH, self.gluten_free_button)))

    def get_add_to_cart_salt_button(self):
        return WebDriverWait(self.driver, 15).until(EC.presence_of_element_located((By.XPATH, self.add_to_cart_salt_button)))


    def get_search_input(self):
        return WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((By.XPATH, self.search_input)))

    def get_catalog_with_bread_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.catalog_with_bread_button)))

    def get_catalog_cruassan_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.cruassan_button)))

    def get_choose_cruassan_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.choose_cruassan_button)))




    # Actions
    def click_catalog_button(self):
        self.get_catalog_button().click()
        print('Клик по кнопке каталога')

    def click_catalog_with_salt_button(self):
        self.get_catalog_with_salt_button().click()
        print('Клик по катологу с солями')

    def click_catalog_direct_salt_button(self):
        self.get_catalog_direct_salt_button().click()
        print('Точный выбор категории соль')

    def click_gluten_free_button(self):
        checkbox = self.get_gluten_free_button()
        self.driver.execute_script("arguments[0].click();", checkbox)
        print('Без глютена фильтр включен')

    def click_add_to_cart_salt_button(self):
        button = self.get_add_to_cart_salt_button()
        # Прокручиваем к кнопке
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.5)
        # Кликаем через JS в обход перекрытия
        self.driver.execute_script("arguments[0].click();", button)

    def click_catalog_button(self):
        self.get_catalog_button().click()
        print('Клик по кнопке каталога')

    def click_catalog_with_bread_button(self):
        self.get_catalog_with_bread_button().click()
        print('Клик каталогу с хлебом')

    def click_catalog_cruassan_button(self):
        self.get_catalog_cruassan_button().click()
        print('Клик каталогу круссанами')

    def click_choose_cruassan_button(self):
        self.get_choose_cruassan_button().click()
        print('Выбор круассана с миндалем')

    # Methods

