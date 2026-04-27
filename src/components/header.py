import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.components.base_component import BaseComponent


class Header(BaseComponent):
    """Top header controls: language switch and view mode buttons."""

    LANG_EN_XPATH = (
        "//span[normalize-space()='En']"
        " | //button[normalize-space()='En']"
        " | //*[contains(@class,'lang') or contains(@class,'language')][.//span[normalize-space()='En']]"
    )
    LANG_MENU_XPATH = (
        "//span[normalize-space()='Uk']"
        " | //button[.//span[normalize-space()='Uk']]"
        " | //a[.//span[normalize-space()='Uk']]"
        " | //*[contains(@class,'lang') or contains(@class,'language')][.//*[normalize-space()='Uk']]"
        " | //span[normalize-space()='Ua' or normalize-space()='UA']"
        " | //span[normalize-space()='Укр']"
    )
    EN_OPTION_XPATH = (
        "//mat-option[.//span[normalize-space()='En']]"
        " | //*[contains(@class,'cdk-overlay-pane')]//span[normalize-space()='En']"
        " | //*[contains(@class,'cdk-overlay-pane')]//button[normalize-space()='En']"
        " | //li[.//*[normalize-space()='En']]"
        " | //button[normalize-space()='En']"
        " | //a[normalize-space()='En']"
    )

    LIST_VIEW_BUTTON = (By.CSS_SELECTOR, "div.change-view button.list")
    CARD_VIEW_BUTTON = (By.CSS_SELECTOR, "div.change-view button.gallery")

    @allure.step("Switch UI language to English")
    def switch_to_english(self):
        if self.driver.find_elements(By.XPATH, self.LANG_EN_XPATH):
            return

        try:
            menu = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, self.LANG_MENU_XPATH))
            )
        except Exception:
            return

        try:
            menu.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", menu)

        try:
            en_option = WebDriverWait(self.driver, 4).until(
                EC.element_to_be_clickable((By.XPATH, self.EN_OPTION_XPATH))
            )
        except Exception:
            return

        try:
            en_option.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", en_option)

    @allure.step("Click list view button")
    def click_list_view(self):
        self.click(self.LIST_VIEW_BUTTON)

    @allure.step("Click card view button")
    def click_card_view(self):
        self.click(self.CARD_VIEW_BUTTON)
