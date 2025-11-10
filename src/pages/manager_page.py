from selenium.webdriver.common.by import By
from .base_page import BasePage
from .add_customer_page import AddCustomerPage
from .customers_page import CustomersPage


class ManagerPage(BasePage):

    path = "/angularJs-protractor/BankingProject/#/manager"

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)


    ADD_CUSTOMER_BUTTON = (By.CSS_SELECTOR, "[ng-click='addCust()']")
    CUSTOMERS_BUTTON = (By.CSS_SELECTOR, "[ng-click='showCust()']")

    def open_page(self, base_url: str):
        self.driver.get(f"{self.base_url}{self.path}")
        return self

    def go_to_add_customer(self) -> AddCustomerPage:
        self.click(self.ADD_CUSTOMER_BUTTON)
        return AddCustomerPage(self.driver, self.base_url)

    def go_to_customers(self) -> CustomersPage:
        self.click(self.CUSTOMERS_BUTTON)
        return CustomersPage(self.driver, self.base_url)