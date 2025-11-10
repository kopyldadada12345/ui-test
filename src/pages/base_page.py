from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    path = ""
    """Базовый класс для Page Object."""

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(f"{self.base_url}{self.path}")
        return self  # чтобы можно было писать ManagerPage(...).open()

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))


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

