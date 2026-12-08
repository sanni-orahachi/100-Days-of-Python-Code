import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import StaleElementReferenceException

# Load environment variables
load_dotenv()

# Promised internet speeds
PROMISED_DOWN = 20.00
PROMISED_UP = 10.00

Y_EMAIL = os.getenv("ACCOUNT_EMAIL")
Y_PASSWORD = os.getenv("ACCOUNT_PASSWORD")

# Website URLs
SPEEDTEST = "https://www.speedtest.net/"
Y_LOGIN_URL = "https://app.100daysofpython.dev/services/y/login"

# Chrome configuration
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)


class InternetSpeedTwitterBot:

    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, timeout=60)
        self.up = 0
        self.down = 0

    def get_internet_speed(self):
        # Retrieve internet speeds from Speedtest
        self.driver.get(SPEEDTEST)

        continue_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "#onetrust-accept-btn-handler")))
        self.driver.execute_script("arguments[0].click();", continue_button)

        self.wait.until(
            ec.invisibility_of_element_located((By.ID, "onetrust-policy"))
        )

        site_button = self.wait.until(
            ec.element_to_be_clickable(
                (By.CSS_SELECTOR, 'button[aria-label="start speed test - connection type multi"]')
            )
        )
        site_button.click()

        upload_locator = (
            By.CSS_SELECTOR,
            '.pure-u-custom-speedtest .pt-6.pb-5 > .mb-2 > .flex.gap-8 > .flex.gap-1\\.5:nth-child(2) h3'
        )

        download_locator = (
            By.CSS_SELECTOR,
            '.pure-u-custom-speedtest .pt-6.pb-5 > .mb-2 > .flex.gap-8 > div:nth-child(1) h3'
        )

        def get_results(driver):
            try:
                download = driver.find_element(*download_locator).text.strip()
                upload = driver.find_element(*upload_locator).text.strip()

                if download not in ("", "--") and upload not in ("", "--"):
                    return float(download), float(upload)

            except StaleElementReferenceException:
                return False

            return False

        self.down, self.up = self.wait.until(get_results)

        print(f"Download: {self.down} Mbps")
        print(f"Upload: {self.up} Mbps")

    def tweet_at_provider(self):
        # Log in to Y and submit the appropriate message
        self.driver.get(Y_LOGIN_URL)
        email = self.wait.until(ec.presence_of_element_located((By.NAME, "email")))
        email.send_keys(Y_EMAIL)
        password = self.wait.until(ec.presence_of_element_located((By.NAME, "password")))
        password.send_keys(Y_PASSWORD)
        submit_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        submit_button.click()

        text_box = self.wait.until(ec.presence_of_element_located((By.CSS_SELECTOR, "#tweet-compose")))

        # Compare measured speeds with promised speeds
        if PROMISED_UP <= self.up and PROMISED_DOWN <= self.down:
            text_box.send_keys(f"Hey MTN, Good job! I was promised the internet speed of {PROMISED_UP}up/"
                               f"{PROMISED_DOWN}down and my internet speed is {self.up}up/{self.down}down")
        else:
            text_box.send_keys(f"Hey MTN, What's going on!!! I was promised the internet speed of {PROMISED_UP}up/"
                               f"{PROMISED_DOWN}down so why is my internet speed {self.up}up/{self.down}down")

        post_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "#post-btn")))
        post_button.click()
        print("Y post was successful!")


# Run the bot
bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
bot.tweet_at_provider()
