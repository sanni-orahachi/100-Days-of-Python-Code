import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

GOOGLE_FORM_ADDRESS = ("https://docs.google.com/forms/d/e/1FAIpQLSdTxXMQOPzmGp4dkLdVIJuQ"
                       "-bYDC7CJVusCffjunw511p3RPg/viewform")
ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"

# Scrape the rental listings from the Zillow website
zillow_website = requests.get(ZILLOW_URL)
website_text = zillow_website.text
soup = BeautifulSoup(website_text, "html.parser")

# Extract property links and addresses
property_card = soup.find_all(name="a", class_="StyledPropertyCardDataArea-anchor")
links = []
addresses = []
for card in property_card:
    link = card.get("href")
    links.append(link)
    address = card.find("address", attrs={"data-test": "property-card-addr"})
    address = address.text
    address = address.replace("|", "")
    address = " ".join(address.split())
    addresses.append(address.strip())

# Extract and clean rental prices
rent_fee = soup.find_all(name="span", attrs={"data-test": "property-card-price"})
prices = []
for rent in rent_fee:
    price = rent.text
    price = price.replace("+/mo", "")
    price = price.replace("/mo", "")
    price = price.replace("+ 1bd", "")
    price = price.replace("+ 1 bd", "")
    price = price.strip()
    prices.append(price)

# Set up Chrome and open the Google Form
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get(GOOGLE_FORM_ADDRESS)
driver.maximize_window()
wait = WebDriverWait(driver, timeout=10)

# Submit each property's details to the Google Form
for address, price, link in zip(addresses, prices, links):
    inputs = wait.until(ec.visibility_of_all_elements_located((By.CSS_SELECTOR, "input.whsOnd.zHQkBf")))
    inputs[0].send_keys(address)
    inputs[1].send_keys(price)
    inputs[2].send_keys(link)
    submit_button = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".NPEfkd.RveJvd.snByac")))
    submit_button.click()
    another_response_link = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".c2gzEf a")))
    another_response_link.click()
