from pathlib import Path

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.components.event_card import EventCard
from src.components.filter_panel import FilterPanel
from src.components.header import Header
from src.pages.base_page import BasePage


class EventsPage(BasePage):
    BASE_URL = "https://www.greencity.cx.ua/#/greenCity/events"

    SEARCH_ICON_LOCATORS = [
        (By.CSS_SELECTOR, "div.create-container div.container-img"),
        (By.CSS_SELECTOR, "div.top-header div.create-container div.container-img"),
        (
            By.XPATH,
            "//div[contains(@class,'top-header')]//div[contains(@class,'create-container')]//div[contains(@class,'container-img')]",
        ),
    ]
    SEARCH_INPUT_LOCATORS = [
        (By.CSS_SELECTOR, "div.create-container input.place-input"),
        (By.CSS_SELECTOR, "input.place-input"),
        (By.CSS_SELECTOR, "div.container-input input[type='text']"),
        (By.CSS_SELECTOR, "div.top-header input.place-input"),
        (
            By.XPATH,
            "//div[contains(@class,'container-input')]//input[@placeholder='Search' or @placeholder='Пошук']",
        ),
    ]
    EMPTY_MESSAGE_XPATH = (
        "//*[contains(., 'matching to this search')]"
        " | //*[contains(., 'find any results')]"
        " | //*[contains(., \"didn't find\") and contains(., 'results')]"
        " | //*[contains(., 'не знайшли') or contains(., 'нічого не знайдено')]"
        " | //*[contains(., 'no results') or contains(., 'No results')]"
    )

    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.filter_panel = FilterPanel(driver)
        self.event_card = EventCard(driver)

    @allure.step("Open Events page")
    def open(self):
        self.driver.get(self.BASE_URL)
        WebDriverWait(self.driver, 15).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        return self

    @allure.step("Prepare page: close popups and switch language to EN")
    def prepare(self):
        self.close_popups_if_present()
        self.header.switch_to_english()
        return self

    @allure.step("Close popups if present")
    def close_popups_if_present(self):
        popup_locators = [
            (By.XPATH, "//button[contains(., 'Accept')]"),
            (By.XPATH, "//button[contains(., 'Прийняти')]"),
            (By.XPATH, "//button[contains(@class, 'close')]"),
            (By.XPATH, "//button[contains(@aria-label, 'Close')]"),
        ]
        for locator in popup_locators:
            elements = self.driver.find_elements(*locator)
            if elements:
                try:
                    elements[0].click()
                except Exception:
                    pass

    @allure.step("Save screenshot: {name}")
    def save_step_screenshot(self, name):
        artifacts_dir = Path(__file__).resolve().parent.parent.parent / "artifacts"
        artifacts_dir.mkdir(parents=True, exist_ok=True)
        path = artifacts_dir / f"{name}.png"
        self.driver.save_screenshot(str(path))

    @allure.step("Scroll page down and up")
    def scroll_down_and_up(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.driver.execute_script("window.scrollTo(0, 0);")

    @allure.step("Apply Past filter")
    def apply_past_filter(self):
        self.wait.until(lambda d: "events" in d.current_url.lower())
        self.filter_panel.enable_past_filter()

    @allure.step("Set list view")
    def set_list_view(self):
        self.header.click_list_view()

    @allure.step("Set card view")
    def set_card_view(self):
        self.header.click_card_view()

    def _click_search_icon(self):
        for locator in self.SEARCH_ICON_LOCATORS:
            try:
                self.click(locator, timeout=6)
                return
            except Exception:
                continue
        raise AssertionError("Search icon not found.")

    def _find_interactable_search_input(self):
        last_error = None
        for locator in self.SEARCH_INPUT_LOCATORS:
            try:
                return WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(locator)
                )
            except Exception as error:
                last_error = error
                continue
        raise AssertionError(f"Search input not interactable: {last_error!r}")

    @allure.step("Search for text: {query}")
    def search_for(self, query):
        self._click_search_icon()
        inp = self._find_interactable_search_input()
        try:
            inp.clear()
        except Exception:
            pass
        inp.send_keys(query)
        inp.send_keys(Keys.ENTER)

    @allure.step("Assert empty message is displayed")
    def assert_empty_message(self):
        WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located((By.XPATH, self.EMPTY_MESSAGE_XPATH))
        )

    @allure.step("Assert zero counter is displayed")
    def assert_zero_counter(self):
        def _pick(driver):
            for el in driver.find_elements(
                By.CSS_SELECTOR, "div.active-filter-container p, div.active-filter-list p"
            ):
                txt = (el.text or "").strip().lower()
                if "0" in txt and (
                    "items found" in txt or "item found" in txt or "знайдено" in txt
                ):
                    return el
            return False

        result = WebDriverWait(self.driver, 15).until(_pick)
        assert result is not False, "Zero counter was not found."
