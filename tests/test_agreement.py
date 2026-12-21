from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.agreement_page import AgreementPage


def test_accept_agreement(driver):
    driver.get("https://authorized-partner.vercel.app")

    driver.find_element(By.LINK_TEXT, "Join Us Now").click()

    agreement_page = AgreementPage(driver)
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.ID, "remember")))

    checkbox = driver.find_element(By.ID, "remember")
    assert checkbox.get_attribute("aria-checked") == "false"
    agreement_page.accept_agreement()

    assert checkbox.get_attribute("aria-checked") == "true"
    agreement_page.click_continue()

    assert driver.current_url.endswith("/register")
