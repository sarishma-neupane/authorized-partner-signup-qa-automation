
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class VerificationPreferencesPage(BasePage):

    Business_registration_number = (
        By.XPATH,
        "//input[@placeholder='Enter your registration number']"
    )

    Preferred_countries = (
        By.XPATH,
        "//*[contains(text(),'Select Your Preferred Countries')]"
    )

    Universities = (
        By.XPATH,
        "//label[contains(.,'Universities')]"
    )

    Colleges = (
        By.XPATH,
        "//label[contains(.,'Colleges')]"
    )

    Certification_details = (
        By.XPATH,
        "//input[@placeholder='E.g., ICEF Certified Education Agent']"
    )

    Document_upload = (
        By.XPATH,
        "//input[@type='file']"
    )

    Submit_button = (
        By.XPATH,
        "//button[contains(text(),'Submit')]"
    )

    def enter_business_details(self, registration, certification):
        self.enter_text(self.Business_registration_number, registration)
        self.enter_text(self.Certification_details, certification)

    def select_country(self, country):
        self.click(self.Preferred_countries)

        option = (
            By.XPATH,
            f"//*[normalize-space(text())='{country}']"
        )

        self.click(option)

    def select_institution_types(self):
        self.click(self.Universities)
        self.click(self.Colleges)

    def upload_documents(self, file_path):
        self.driver.find_element(*self.Document_upload).send_keys(file_path)

    def click_submit(self):
        self.click(self.Submit_button)



