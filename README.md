# Authorized Partner Signup Automation

## Project Overview

This project automates the signup process of the Authorized Partner platform using Selenium WebDriver and Pytest.

The project follows the Page Object Model (POM) design pattern to keep the automation code organized and reusable.

**Website:** https://authorized-partner.vercel.app/

## Tools and Technologies

- Python 3.14
- Selenium WebDriver 4.55.0
- Pytest 9.2.0
- Pytest HTML 4.2.0
- Requests
- Mail.tm API
- Google Chrome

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

## Features Automated

- Opening the signup website
- Accepting the user agreement
- Empty and invalid input validation
- Account registration with valid details
- Temporary email creation using Mail.tm
- Automatic email OTP retrieval and verification
- Agency details submission
- Professional experience details
- Verification preferences
- Document upload
- Final profile dashboard verification

## Environment and Setup

**Prerequisites:**
- Python installed
- Google Chrome installed
- Internet connection

**Installation:**

1. Clone the repository:

```bash
git clone https://github.com/sarishma-neupane/authorized-partner-signup-qa-automation.git
```

2. Navigate to the project:

```bash
cd authorized-partner-signup-qa-automation
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run all tests:

```bash
pytest tests/test_account_setup.py -v -s
```

Run only the valid signup test:

```bash
pytest tests/test_account_setup.py::test_valid_account_details -v -s
```

Generate an HTML test report:

```bash
pytest tests/test_account_setup.py -v -s --html=report.html --self-contained-html
```

## Test Data

- Test account details are generated during execution.
- Temporary email addresses are created using the Mail.tm API.
- OTP is retrieved automatically from the temporary email inbox.
- A sample document (`test_document.txt`) is used for document upload.

## Notes

- Google Chrome must be installed before running the tests.
- An active internet connection is required.
- The signup test creates a new temporary account each time it runs.
- Successful execution depends on the availability of the application and Mail.tm service.
