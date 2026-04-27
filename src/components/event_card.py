import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.components.base_component import BaseComponent


class EventCard(BaseComponent):
    """Events list/cards and view mode state checks."""

    EVENTS_CONTAINER = (
        By.CSS_SELECTOR,
        "app-events, .events-list, .events-container, [class*='events']",
    )
    LIST_ACTIVE_XPATH = (
        "//div[contains(@class,'change-view')]//button[contains(@class,'list')][@aria-pressed='true']"
        " | //button[contains(@class,'list')][@aria-pressed='true']"
    )
    CARD_ACTIVE_XPATH = (
        "//div[contains(@class,'change-view')]//button[contains(@class,'gallery')][@aria-pressed='true']"
        " | //button[contains(@class,'gallery')][@aria-pressed='true']"
    )

    @allure.step("Wait until events area is visible")
    def wait_for_events_area(self):
        self.wait.until(EC.presence_of_element_located(self.EVENTS_CONTAINER))

    @allure.step("Assert list layout is active")
    def assert_list_layout_active(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.LIST_ACTIVE_XPATH)))

    @allure.step("Assert card layout is active")
    def assert_card_layout_active(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.CARD_ACTIVE_XPATH)))
