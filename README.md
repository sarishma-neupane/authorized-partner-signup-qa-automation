# Authorized Partner Signup Automation

## Project Overview

This project automates the signup process of the Authorized Partner platform using Selenium WebDriver and Pytest.

The automation follows the Page Object Model (POM) to keep test cases organized and reusable.

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Requests
- Mail.tm API
- Pytest HTML Report

## Project Structure

```text
authorized-partner-signup-automation/
│
├── pages/
│   ├── base_page.py
│   ├── agreement_page.py
│   ├── account_setup_page.py
│   ├── email_verification_page.py
│   ├── agency_details_page.py
│   ├── professional_experience_page.py
│   └── verification_preferences_page.py
│
├── tests/
│   ├── test_browser.py
│   ├── test_agreement.py
│   └── test_account_setup.py
│
├── utils/
│   └── email_helper.py
│
├── test_document.txt
├── conftest.py
├── requirements.txt
└── README.md
```

## Features Tested

- Opening the signup website
- Accepting the agreement
- Empty account details validation
- Invalid account details validation
- Account registration with valid details
- Email OTP verification using Mail.tm
- Agency details submission
- Professional experience details
- Verification preferences and document upload

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd authorized-partner-signup-automation
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_browser.py -v
pytest tests/test_agreement.py -v
pytest tests/test_account_setup.py -v
```

## Test Reports

Generate an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

## Notes

- Google Chrome must be installed.
- Selenium WebDriver is used for browser automation.
- Mail.tm is used for temporary email creation and OTP retrieval.
- The full signup test creates a temporary account and depends on the availability of the application and email service.