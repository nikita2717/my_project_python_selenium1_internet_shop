from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base
import time


class Cart_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver


    # Locators

    cart_button = '//a[@class="UniversMainIcBtn _cart js-delivery__basketHeader "]'

    cash_button = '(//span[@class="VV_UIListItem__Col _ia"])[2]'

    need_change_toogle = '(//span[@class="VV_Toggler__Bg"])[1]'

    close_pop_up = '//button[@class="VV_ModalCloser _white-opacity"]'

    # Getters

    def get_cart_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.cart_button)))

    def get_cash_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.cash_button)))

    def get_need_change_toogle(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.need_change_toogle)))

    def get_close_pop_up(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.close_pop_up)))

    # Actions

    def click_cart_button(self):
        self.get_cart_button().click()

    def click_cash_button(self):
        self.get_cash_button().click()

    def click_need_change_toogle(self):
        self.get_need_change_toogle().click()

    def click_need_change_toogle(self):
        self.get_close_pop_up().click()

    # Methods

    def transition_to_cart(self):
        self.click_cart_button()
        self.click_cash_button()
        time.sleep(5)
        self.click_need_change_toogle()
        time.sleep(5)
        self.click_need_change_toogle()
    
