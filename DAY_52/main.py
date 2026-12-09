import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException

load_dotenv()

EMAIL = os.getenv("ACCOUNT_EMAIL")
PASSWORD = os.getenv("ACCOUNT_PASSWORD")
SIMILAR_ACCOUNT = "chefsteps"
BASE_URL = "https://app.100daysofpython.dev/services/share-a-naan"

# Chrome configuration
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)


class InstaFollower:

    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, timeout=10)

    def login(self):
        # Log in to the account
        self.driver.get(BASE_URL)
        email = self.wait.until(ec.presence_of_element_located((By.NAME, "username")))
        email.send_keys(EMAIL)
        password = self.wait.until(ec.presence_of_element_located((By.NAME, "password")))
        password.send_keys(PASSWORD)
        login_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        login_button.click()

        # Dismiss the login and notification popups
        save_login_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "div.naan-popup-dismiss")))
        save_login_button.click()
        notifs_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "button.naan-popup-dismiss")))
        notifs_button.click()

    def find_followers(self):
        # Search for the similar account
        search_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".naan-rail-item")))
        search_button.click()
        search_box = self.wait.until(ec.presence_of_element_located((By.CSS_SELECTOR, "input.naan-search-input")))
        search_box.send_keys(SIMILAR_ACCOUNT)
        account_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".naan-search-row")))
        account_button.click()

        # Open the account's followers list
        followers_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".naan-followers-link")))
        followers_button.click()
        scroll_bar = self.wait.until(ec.presence_of_element_located((By.CSS_SELECTOR, ".followers-scroll._aano")))

        # Scroll until no more followers are loaded
        boolean = True
        while boolean:
            scroll_height = self.driver.execute_script("return arguments[0].scrollHeight;", scroll_bar)
            self.driver.execute_script("""
                    arguments[0].scrollTop = arguments[0].scrollHeight;
                """, scroll_bar)
            try:
                self.wait.until(lambda driver: self.driver.execute_script("return arguments[0].scrollHeight;",
                                                                          scroll_bar) > scroll_height)
            except TimeoutException:
                boolean = False

    def follow(self):
        # Get Follow buttons inside the followers list only
        followers = (self.driver.find_elements(By.CSS_SELECTOR, ".followers-scroll .naan-follow-btn"))

        for follower in followers:
            follow_button = self.wait.until(ec.element_to_be_clickable(follower))
            try:
                follow_button.click()
            except ElementClickInterceptedException:
                # Dismiss the confirmation popup when an account is already followed
                cancel_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR,
                                                                            ".naan-unfollow-cancel")))
                cancel_button.click()
            time.sleep(1)


bot = InstaFollower()
bot.login()
bot.find_followers()
bot.follow()
