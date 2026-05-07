
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from base.base_class import Base

class Login_page(Base):

    url = 'https://vkusvill.ru/'

    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    # Locators


    # Getters


    # Actions


    # Methods

    def go_to_site(self):
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.get_current_url()
        self.assert_url('https://vkusvill.ru/')

