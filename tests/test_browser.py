def test_open_browser(driver):
    driver.get("https://authorized-partner.vercel.app/")

    #print("Page title",driver.title)
    assert driver.title =="THE - Global Education Recruitment Platform"