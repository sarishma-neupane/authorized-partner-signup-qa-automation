from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AgreementPage(BasePage):
    Agreement_checkbox=(By.ID,"remember")
    Continue_button=(By.XPATH, "//button[normalize-space()='Continue']")

    def accept_agreement(self):
        self.click(self.Agreement_checkbox)

    def click_continue(self):
        self.click(self.Continue_button)