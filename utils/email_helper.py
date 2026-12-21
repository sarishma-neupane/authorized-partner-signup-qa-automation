
import requests
import time
import re
import random


def create_test_email():

    password = "TestPassword123!"

    response = requests.get(
        "https://api.mail.tm/domains",
        timeout=10
    )
    response.raise_for_status()

    domain = response.json()["hydra:member"][0]["domain"]

    email = "qatest" + str(random.randint(100000, 999999)) + "@" + domain

    requests.post(
        "https://api.mail.tm/accounts",
        json={"address": email, "password": password},
        timeout=10
    ).raise_for_status()

    response = requests.post(
        "https://api.mail.tm/token",
        json={"address": email, "password": password},
        timeout=10
    )
    response.raise_for_status()

    token = response.json()["token"]

    print("Test email created:", email)

    return email, token


def get_otp(token):

    headers = {"Authorization": "Bearer " + token}

    for attempt in range(15):

        print(f"Checking inbox... Attempt {attempt + 1}/15")

        response = requests.get(
            "https://api.mail.tm/messages",
            headers=headers,
            timeout=10
        )
        response.raise_for_status()

        emails = response.json()["hydra:member"]

        for email in emails:

            subject = email.get("subject", "")
            print("Email received:", subject)

            if "Signup Confirm OTP" in subject:

                response = requests.get(
                    "https://api.mail.tm/messages/" + email["id"],
                    headers=headers,
                    timeout=10
                )
                response.raise_for_status()

                email_data = response.json()

                email_text = email_data.get("text", "")

                otp = re.search(r"\b\d{6}\b", email_text)

                if otp:
                    print("OTP received successfully.")
                    return otp.group()

                print("Matching email found, but OTP was not in its text.")

        time.sleep(2)

    raise Exception("OTP email was not received")


