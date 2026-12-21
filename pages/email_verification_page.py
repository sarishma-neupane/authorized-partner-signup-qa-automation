from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class EmailVerificationPage(BasePage):
    OTP_input=(By.CSS_SELECTOR,"input[data-input-otp='true']")
    Verify_button=(By.XPATH,"//button[normalize-space()='Verify Code']")

    def verify_otp(self, otp):
        self.enter_text(self.OTP_input, otp)
        self.click(self.Verify_button)