
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProfessionalExperiencePage(BasePage):

    Experience_dropdown = (By.XPATH, "//button[@role='combobox']")
    Students_recruited = (By.NAME, "number_of_students_recruited_annually")
    Focus_area = (By.NAME, "focus_area")
    Success_metrics = (By.NAME, "success_metrics")

    Career_counseling = (By.XPATH, "//button[@role='checkbox'][1]")
    Admission_applications = (By.XPATH, "//button[@role='checkbox'][2]")
    Visa_processing = (By.XPATH, "//button[@role='checkbox'][3]")
    Test_preparation = (By.XPATH, "//button[@role='checkbox'][4]")

    Next_button = (By.XPATH, "//button[@type='submit']")

    def enter_experience_details(self, students, focus, metrics):

        self.click(self.Experience_dropdown)
        self.click((By.XPATH, "//*[normalize-space()='1 year']"))

        self.enter_text(self.Students_recruited, students)
        self.enter_text(self.Focus_area, focus)
        self.enter_text(self.Success_metrics, metrics)

        self.click(self.Career_counseling)
        self.click(self.Admission_applications)
        self.click(self.Visa_processing)
        self.click(self.Test_preparation)

    def click_next(self):
        self.click(self.Next_button)
