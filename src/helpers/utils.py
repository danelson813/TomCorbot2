# TomCorbot/src/helpoers/utils.py

from fake_useragent import UserAgent
from selenium import webdriver
from bs4 import BeautifulSoup
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from time import sleep

url = "https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population_density"


def get_soup(url_: str) -> BeautifulSoup:
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--incognito")
    ua = UserAgent()
    user_agent = ua.random
    options.add_argument(f"user-agent:{user_agent}")
    with webdriver.Firefox(
        service=Service("/Users/geckodriver"), options=options
    ) as driver:
        driver.get(url_)
        sleep(2)
        driver.maximize_window()
        driver.save_screenshot("homepage.png")
        soup = BeautifulSoup(driver.page_source, "html.parser")

        return soup


if __name__ == "__main__":
    get_soup(url)
