from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AgencyDetailsPage(BasePage):
    Agency_name = (By.NAME, "agency_name")
    Role_in_agency = (By.NAME, "role_in_agency")
    Agency_email = (By.NAME, "agency_email")
    Agency_website = (By.NAME, "agency_website")
    Agency_address = (By.NAME, "agency_address")
    Region_dropdown = (By.XPATH, "//button[@role='combobox']")
    Next_button = (By.XPATH, "//button[normalize-space()='Next']")

    def enter_agency_details(self, name, role, email, website, address):
        self.enter_text(self.Agency_name, name)
        self.enter_text(self.Role_in_agency, role)
        self.enter_text(self.Agency_email, email)
        self.enter_text(self.Agency_website, website)
        self.enter_text(self.Agency_address, address)

    def select_region(self, region):
        self.click(self.Region_dropdown)
        self.click((By.XPATH, f"//span[normalize-space()='{region}']"))

    def click_next(self):
        self.click(self.Next_button)