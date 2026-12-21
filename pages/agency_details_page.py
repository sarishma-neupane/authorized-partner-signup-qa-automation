
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AgencyDetailsPage(BasePage):

    Agency_name = (By.NAME, "agency_name")
    Role_in_agency = (By.NAME, "role_in_agency")
    Agency_email = (By.NAME, "agency_email")
    Agency_website = (By.NAME, "agency_website")
    Agency_address = (By.NAME, "agency_address")

    Region_dropdown = (
        By.XPATH,
        "//*[contains(text(),'Select Your Region of Operation')]"
    )

    Next_button = (
        By.XPATH,
        "//button[contains(text(),'Next')]"
    )

    def enter_agency_details(self, name, role, email, website, address):
        self.enter_text(self.Agency_name, name)
        self.enter_text(self.Role_in_agency, role)
        self.enter_text(self.Agency_email, email)
        self.enter_text(self.Agency_website, website)
        self.enter_text(self.Agency_address, address)

    def select_region(self, region):
        self.click(self.Region_dropdown)

        option = (
            By.XPATH,
            f"//*[normalize-space(text())='{region}']"
        )

        self.click(option)

    def click_next(self):
        self.click(self.Next_button)


