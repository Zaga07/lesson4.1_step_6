from .base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from .locators import LoginPageLocators
from .locators import RegistrFormPageLocators
from selenium.common.exceptions import TimeoutException

class LoginPage(BasePage):
    def should_be_login_page(self):
        self.should_be_login_url()
        self.should_be_login_form()
        self.should_be_register_form()

    def should_be_login_url(self):
        try:
            WebDriverWait(self.browser, 10).until(EC.url_contains("login"))
            assert True
        except TimeoutException:
            assert False, f"URL не содержит 'login'. Текущий адрес: {self.url}"

    def should_be_login_form(self):
        assert self.is_element_present(*LoginPageLocators.LOGIN_LINK), "Login link is not presented"

    def should_be_register_form(self):
        assert self.is_element_present(*RegistrFormPageLocators.REGISTRATION_FORM), "Нет формы регистрации"