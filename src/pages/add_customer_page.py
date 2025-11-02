from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


class AddCustomerPage(BasePage):
    """Раздел добавления клиента."""

    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[ng-model='fName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[ng-model='lName']")
    POST_CODE_INPUT = (By.CSS_SELECTOR, "input[ng-model='postCd']")
    ADD_CUSTOMER_SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")

    def create_customer(self, first_name: str, last_name: str, post_code: str) -> str:
        self.fill_input(self.FIRST_NAME_INPUT, first_name)
        self.fill_input(self.LAST_NAME_INPUT, last_name)
        self.fill_input(self.POST_CODE_INPUT, post_code)
        self.click(self.ADD_CUSTOMER_SUBMIT)

        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        return alert_text