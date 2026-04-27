import allure
from selenium.webdriver.support.ui import WebDriverWait


class BaseComponent:
    """Base class for all reusable UI components."""

    def __init__(self, driver, root=None, timeout=15):
        self.driver = driver
        self.root = root
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Find element in component: {locator}")
    def find(self, locator):
        context = self.root if self.root is not None else self.driver
        return context.find_element(*locator)

    @allure.step("Find elements in component: {locator}")
    def find_all(self, locator):
        context = self.root if self.root is not None else self.driver
        return context.find_elements(*locator)

    @allure.step("Click component element: {locator}")
    def click(self, locator):
        element = self.find(locator)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)
        return element
