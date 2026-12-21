
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProfessionalExperiencePage(BasePage):

    Experience_dropdown = (
        By.XPATH,
        "//button[contains(.,'Select Your Experience Level')]"
    )

    Experience_option = (
        By.XPATH,
        "//*[@role='option'][normalize-space()='1 year']"
    )

    Students_recruited = (
        By.NAME,
        "number_of_students_recruited_annually"
    )

    Focus_area = (By.NAME, "focus_area")
    Success_metrics = (By.NAME, "success_metrics")

    Career_counseling = (
        By.XPATH,
        "//label[contains(.,'Career Counseling')]"
    )

    Admission_applications = (
        By.XPATH,
        "//label[contains(.,'Admission Applications')]"
    )

    Visa_processing = (
        By.XPATH,
        "//label[contains(.,'Visa Processing')]"
    )

    Test_preparation = (
        By.XPATH,
        "//label[contains(.,'Test Prepration')]"
    )

    Next_button = (
        By.XPATH,
        "//button[contains(text(),'Next')]"
    )

    def enter_experience_details(self, students, focus, metrics):
        self.click(self.Experience_dropdown)
        self.click(self.Experience_option)

        self.enter_text(self.Students_recruited, students)
        self.enter_text(self.Focus_area, focus)
        self.enter_text(self.Success_metrics, metrics)

        self.click(self.Career_counseling)
        self.click(self.Admission_applications)
        self.click(self.Visa_processing)
        self.click(self.Test_preparation)

    def click_next(self):
        self.click(self.Next_button)

