from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс для Page Object."""

    def __init__(self, driver, timeout: int = 30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def fill_input(self, locator, value: str):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)
        return element

    def get_texts(self, locator):
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        return [element.text.strip() for element in elements]

    def get_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))