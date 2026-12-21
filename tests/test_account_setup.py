import time
import os
import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.agreement_page import AgreementPage
from pages.account_setup_page import AccountSetupPage
from pages.email_verification_page import EmailVerificationPage
from pages.agency_details_page import AgencyDetailsPage
from pages.professional_experience_page import ProfessionalExperiencePage
from pages.verification_preferences_page import VerificationPreferencesPage

from utils.email_helper import create_test_email, get_otp


def open_account_setup(driver):
    driver.get("https://authorized-partner.vercel.app/")

    join_button = (By.XPATH,"//button[normalize-space()='Join Us Now']")

    WebDriverWait(driver, 15).until(EC.element_to_be_clickable(join_button)).click()

    agreement = AgreementPage(driver)
    agreement.accept_agreement()
    agreement.click_continue()

    account = AccountSetupPage(driver)

    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(account.First_name))

    return account


def test_empty_account_setup(driver):
    account = open_account_setup(driver)

    account.click_next()

    page_text = driver.find_element(By.TAG_NAME, "body").text

    assert "First name must be at least 2 characters" in page_text
    assert "Last name must be at least 2 characters" in page_text
    assert "Invalid email address" in page_text
    assert "Password must be at least 8 characters" in page_text


def test_invalid_account_details(driver):
    account = open_account_setup(driver)

    account.enter_first_name("A")
    account.enter_last_name("B")
    account.enter_email_address("invalid-email")
    account.enter_password("abc123")
    account.enter_confirmpassword("abc123")

    account.click_next()

    page_text = driver.find_element(By.TAG_NAME, "body").text

    assert "Password must be at least 8 characters" in page_text


def test_valid_account_details(driver):
    account = open_account_setup(driver)

    test_email, email_token = create_test_email()
    print("Signup email:", test_email)

    phone_number = (f"{random.choice(['984', '985', '986'])}"f"{random.randint(1000000, 9999999)}")

    account.enter_first_name("Test")
    account.enter_last_name("User")
    account.enter_email_address(test_email)
    account.enter_phone_number(phone_number)
    account.enter_password("Test@12345")
    account.enter_confirmpassword("Test@12345")

    account.click_next()

    email_page = EmailVerificationPage(driver)

    WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located(email_page.OTP_input)
    )

    otp = get_otp(email_token)
    email_page.verify_otp(otp)

    agency = AgencyDetailsPage(driver)

    WebDriverWait(driver, 30).until(EC.visibility_of_element_located(agency.Agency_name))

    print("OTP verified successfully. Agency Details page opened.")

    agency.enter_agency_details("XYZ travel agency","Manager","agency@gmail.com","www.google.com","Kathmandu, Nepal")

    agency.select_region("Nepal")
    agency.click_next()

    experience = ProfessionalExperiencePage(driver)

    WebDriverWait(driver, 30).until(EC.visibility_of_element_located(experience.Students_recruited))

    experience.enter_experience_details("50","Undergraduate admissions to Canada","90")

    experience.click_next()

    verification = VerificationPreferencesPage(driver)

    WebDriverWait(driver, 30).until(EC.visibility_of_element_located(verification.Business_registration_number))

    verification.enter_business_details("12345","ICEF Certified Education Agent")

    verification.select_country("Canada")
    verification.select_institution_types()

    file_path = os.path.abspath("test_document.txt")
    verification.upload_documents(file_path)

    verification.click_submit()

    # Wait for the profile dashboard after submission
    WebDriverWait(driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='My Profile']")))

    assert driver.find_element(By.XPATH, "//*[normalize-space()='Agency Details']").is_displayed()

    print("Signup completed successfully. Profile dashboard displayed.")

    time.sleep(10)

