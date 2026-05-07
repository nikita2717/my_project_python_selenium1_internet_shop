import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Adress_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators

    new_adress_button = '//button[@class="VV23_RWayModal_Main__AddAddressBtn js-my-addresses-add-new-button"]'

    text_adress_area = '//textarea[@id="js-my-addresses-address"]'

    confirm_adress_button = '(//button[@class="VV_DMenuContentElement__Link"])[9]'

    dbl_confirm_adress_button = "(//button[@class='VV_Button _desktop-lg _tablet-lg _mobile-lg _block' and contains(text(),'Выбрать')])[1]"

    confirm_delivery_time = "//div[@class='VV_Radio__Col _checked-title rtext _desktop-sm' and contains(text(),'Выбрано')]"



    # Data

    direct_adress = 'Москва, Люблинская улица, 78к1'

    # Getters

    def get_new_adress_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.new_adress_button)))

    def get_text_adress_area(self):
        return WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((By.XPATH, self.text_adress_area)))

    def get_confirm_adress_button(self):
        return WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((By.XPATH, self.confirm_adress_button)))

    def get_dbl_confirm_adress_button(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.dbl_confirm_adress_button)))

    def get_confirm_delivery_time(self):
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((By.XPATH, self.confirm_delivery_time)))

    # Actions

    def click_new_adress_button(self):
        self.get_new_adress_button().click()

    def click_text_adress_area(self):
        self.get_text_adress_area().click()

    def send_text_adress_area(self):
        self.get_text_adress_area().send_keys(self.direct_adress)

    def click_confirm_adress_button(self):
        self.get_confirm_adress_button().click()

    def click_dbl_confirm_adress_button(self):
        self.get_dbl_confirm_adress_button().click()

    def click_confirm_delivery_time(self):
        self.get_confirm_delivery_time().click()

    # Methods

    def create_new_adress(self):
        self.click_new_adress_button()
        self.click_text_adress_area()
        self.get_text_adress_area().clear()
        self.send_text_adress_area()
        self.click_confirm_adress_button()
        self.click_dbl_confirm_adress_button()
        self.click_confirm_delivery_time()

