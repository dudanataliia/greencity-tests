import pytest
from selenium import webdriver

from src.pages.events_page import EventsPage


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1080")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(1)
    yield drv
    drv.quit()


@pytest.fixture
def events_page(driver):
    page = EventsPage(driver)
    page.open()
    page.prepare()
    return page
