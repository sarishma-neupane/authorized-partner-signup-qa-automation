
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class VerificationPreferencesPage(BasePage):

    Business_registration_number = (By.NAME, "business_registration_number")
    Preferred_countries = (By.XPATH, "//button[@role='combobox']")

    Universities = (By.XPATH, "//button[@role='checkbox'][1]")
    Colleges = (By.XPATH, "//button[@role='checkbox'][2]")
    Vocational_school = (By.XPATH, "//button[@role='checkbox'][3]")
    Other = (By.XPATH, "//button[@role='checkbox'][4]")

    Certification_details = (By.NAME, "certification_details")
    Document_upload = (By.XPATH, "//input[@type='file']")
    Submit_button = (By.XPATH, "//button[@type='submit']")

    def enter_business_details(self, registration, certification):
        self.enter_text(self.Business_registration_number, registration)
        self.enter_text(self.Certification_details, certification)

    def select_country(self, country):
        self.click(self.Preferred_countries)
        self.click((By.XPATH, f"//span[normalize-space()='{country}']"))

    def select_institution_types(self):
        self.click(self.Universities)
        self.click(self.Colleges)
        self.click(self.Vocational_school)
        self.click(self.Other)

    def upload_documents(self, file_path):
        self.driver.find_element(*self.Document_upload).send_keys(file_path)

    def click_submit(self):
        self.click(self.Submit_button)
