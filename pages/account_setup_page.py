from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountSetupPage(BasePage):
    First_name=(By.NAME,"firstName")
    Last_name=(By.NAME,"lastName")
    Email_address=(By.NAME,"email")
    Phone_number=(By.NAME,"phoneNumber")
    Password=(By.NAME,"password")
    Confirm_password=(By.NAME,"confirmPassword")
    Next_Button = (By.XPATH, "//button[normalize-space()='Next']")

    def enter_first_name(self,first_name):
        self.enter_text(self.First_name,first_name)

    def enter_last_name(self,last_name):
        self.enter_text(self.Last_name,last_name)

    def enter_email_address(self,email_address):
        self.enter_text(self.Email_address,email_address)

    def enter_phone_number(self,phone_number):
        self.enter_text(self.Phone_number,phone_number)

    def enter_password(self,password):
        self.enter_text(self.Password,password)

    def enter_confirmpassword(self,confirm_password):
        self.enter_text(self.Confirm_password,confirm_password)

    def click_next(self):
        self.click(self.Next_Button)