import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.components.base_component import BaseComponent


class FilterPanel(BaseComponent):
    """Event filters and active filter counters/chips."""

    EVENT_TIME_XPATH = (
        "//*[normalize-space()='Event time']"
        " | //*[normalize-space()='Час події']"
    )
    PAST_OPTION_XPATH = (
        "//mat-option[.//span[normalize-space()='Past'] or contains(@id,'Past') or contains(@id,'past')]"
        " | //mat-option[.//span[contains(.,'Минул')] or contains(@id,'past')]"
        " | //div[contains(@class,'cdk-overlay-pane')]//*[contains(@class,'mdc-list-item__primary-text') and normalize-space()='Past']"
        " | //div[contains(@class,'cdk-overlay-pane')]//*[contains(@class,'mdc-list-item__primary-text') and contains(.,'Минул')]"
        " | //div[contains(@class,'dropdown')]//span[normalize-space()='Past']"
    )
    ACTIVE_PAST_CHIP_XPATH = (
        "//*[contains(., 'Past') and contains(@class, 'filter')]"
        " | //*[contains(., 'Минул') and contains(@class, 'filter')]"
        " | //*[contains(., 'Past')]"
        " | //*[contains(., 'Минул')]"
    )
    CLOSE_PAST_CHIP_LOCATORS = [
        (By.CSS_SELECTOR, "div.active-filter-container img.cross-img"),
        (By.CSS_SELECTOR, "div.active-filter-container img[alt='cross']"),
        (
            By.XPATH,
            "//div[contains(@class,'active-filter-list')]//div[contains(@class,'chips')]"
            "//div[contains(@class,'cross-container')]//img[contains(@class,'cross-img') or @alt='cross']",
        ),
    ]
    COUNTER_XPATH = (
        "//div[contains(@class,'active-filter-container')]//p"
        " | //*[contains(., 'Items found')]"
        " | //*[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'items found')]"
        " | //*[contains(., 'знайдено')]"
    )
    ACTIVE_PAST_CHIP_IN_LIST_XPATH = (
        "//div[contains(@class,'active-filter-list')]//div[contains(@class,'chips')]"
        "//div[contains(@class,'active-filter')][contains(.,'Past') or contains(.,'Минул')]"
    )

    @allure.step("Open 'Event time' filter")
    def open_event_time_filter(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.EVENT_TIME_XPATH))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Enable Past filter")
    def enable_past_filter(self):
        self.open_event_time_filter()
        option = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.PAST_OPTION_XPATH))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", option)
        try:
            option.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", option)

    @allure.step("Assert active Past chip is visible")
    def assert_past_chip_visible(self):
        chip = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, self.ACTIVE_PAST_CHIP_XPATH))
        )
        assert chip is not None, "Past filter chip/text is not displayed."

    @allure.step("Get events counter text")
    def get_counter_text(self):
        el = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, self.COUNTER_XPATH))
        )
        return (el.text or "").strip()

    @allure.step("Close Past filter chip")
    def close_past_chip(self):
        for locator in self.CLOSE_PAST_CHIP_LOCATORS:
            try:
                chip = WebDriverWait(self.driver, 8).until(
                    EC.element_to_be_clickable(locator)
                )
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", chip
                )
                try:
                    chip.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", chip)
                return
            except Exception:
                continue
        raise AssertionError("Close icon for Past filter chip was not found.")

    @allure.step("Assert Past chip is removed")
    def assert_past_chip_removed(self):
        WebDriverWait(self.driver, 15).until(
            lambda d: len(
                d.find_elements(By.XPATH, self.ACTIVE_PAST_CHIP_IN_LIST_XPATH)
            )
            == 0
        )
