# from typing import List, Dict
#
# from selenium.webdriver.common.by import By
# from selenium.common.exceptions import StaleElementReferenceException
#
# from .base_page import BasePage
#
#
# class CustomersPage(BasePage):
#     """Раздел со списком клиентов."""
#
#     TABLE_ROWS = (By.CSS_SELECTOR, "table tbody tr")
#     FIRST_NAME_HEADER = (By.CSS_SELECTOR, "table thead tr th:nth-child(1)")
#
#     def _fetch_rows(self):
#         return self.get_elements(self.TABLE_ROWS)
#
#     def get_customers(self) -> List[Dict[str, str]]:
#         rows = self._fetch_rows()
#         customers = []
#         for row in rows:
#             cells = row.find_elements(By.TAG_NAME, "td")
#             customers.append(
#                 {
#                     "first_name": cells[0].text.strip(),
#                     "last_name": cells[1].text.strip(),
#                     "post_code": cells[2].text.strip(),
#                     "row_element": row,
#                 }
#             )
#         return customers
#
#     # def get_first_names(self) -> List[str]:
#     #     return [customer["first_name"] for customer in self.get_customers()]
#     FIRST_NAME_HEADER = (By.XPATH, "//table//thead//th[contains(., 'First Name')]")
#     TABLE_ROWS = (By.CSS_SELECTOR, "table tbody tr")
#
#     def sort_by_first_name(self):
#         # ждём, пока строки вообще появятся
#         self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
#
#         header = self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME_HEADER))
#
#         # прокрутка и клик через JS (обходит проверку кликабельности Selenium)
#         self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
#         self.driver.execute_script("arguments[0].click();", header)
#
#         # подождать, пока таблица обновится (можно заменить на более точное ожидание)
#         time.sleep(1)
#
#     def sort_by_first_name(self):
#         self.click(self.FIRST_NAME_HEADER)
#
#     def is_customer_present(self, first_name: str, last_name: str, post_code: str) -> bool:
#         for customer in self.get_customers():
#             if (
#                 customer["first_name"] == first_name
#                 and customer["last_name"] == last_name
#                 and customer["post_code"] == post_code
#             ):
#                 return True
#         return False
#
#     def count_customer_occurrences(self, first_name: str) -> int:
#         return self.get_first_names().count(first_name)
#
#     def delete_customer_by_first_name(self, first_name: str) -> bool:
#         customers = self.get_customers()
#         for customer in customers:
#             if customer["first_name"] == first_name:
#                 try:
#                     delete_button = customer["row_element"].find_element(By.TAG_NAME, "button")
#                     delete_button.click()
#                     self.wait.until(lambda _: first_name not in self.get_first_names())
#                     return True
#                 except StaleElementReferenceException:
#                     # если DOM обновился быстрее, проверяем наличие клиента повторно
#                     return first_name not in self.get_first_names()
#         return False

import time
from typing import Dict, List

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


class CustomersPage(BasePage):
    """Раздел со списком клиентов."""


    TABLE_ROWS = (By.CSS_SELECTOR, "table tbody tr")
    FIRST_NAME_HEADER = (
        By.XPATH,
        "//table//a[contains(@ng-click, \"sortType = 'fName'\")]"
    )

    def _fetch_rows(self):
        return self.get_elements(self.TABLE_ROWS)

    def get_customers(self) -> List[Dict[str, str]]:
        """Возвращает список клиентов из таблицы."""
        rows = self._fetch_rows()
        customers = []
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            customers.append(
                {
                    "first_name": cells[0].text.strip(),
                    "last_name": cells[1].text.strip(),
                    "post_code": cells[2].text.strip(),
                    "row_element": row,
                }
            )
        return customers

    def get_first_names(self) -> List[str]:
        """Возвращает список имён (First Name)."""
        return [customer["first_name"] for customer in self.get_customers()]

    # def sort_by_first_name(self):
    #     """Кликает по заголовку First Name для сортировки таблицы."""
    #     self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
    #     header = self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME_HEADER))
    #     self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
    #     self.driver.execute_script("arguments[0].click();", header)
    #     time.sleep(1)  # даём таблице обновиться; при желании заменить на явное ожидание

    # from selenium.webdriver.support import expected_conditions as EC
    #
    # def sort_by_first_name(self):
    #     # ждём, пока строки появятся
    #     self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
    #
    #     header = self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_HEADER))
    #     self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
    #     self.driver.execute_script("arguments[0].click();", header)
    #
    #     # даём Angular обновить таблицу
    #     time.sleep(1)

    from selenium.webdriver.support import expected_conditions as EC

    # def sort_by_first_name(self):
    #     # Ждём, пока строки появятся
    #     self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
    #
    #     header = self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_HEADER))
    #     self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
    #     self.driver.execute_script("arguments[0].click();", header)
    #
    #     # даём Angular время обновить таблицу (1-2 секунды)
    #     time.sleep(1)

    def sort_by_first_name(self, order: str = "asc"):
        """Сортирует клиентов по имени, гарантируя нужный порядок (asc|desc)."""
        self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))

        desired_reverse = order.lower() == "desc"

        for attempt in range(2):
            header = self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_HEADER))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
            self.driver.execute_script("arguments[0].click();", header)
            time.sleep(1)

            names = self.get_first_names()
            sorted_names = sorted(names, key=lambda x: x.lower(), reverse=desired_reverse)
            if names == sorted_names:
                return names

        raise AssertionError(f"Не удалось отсортировать клиентов по First Name ({order})")

    def is_customer_present(self, first_name: str, last_name: str, post_code: str) -> bool:
        """Проверяет, есть ли клиент с заданными данными."""
        for customer in self.get_customers():
            if (
                customer["first_name"] == first_name
                and customer["last_name"] == last_name
                and customer["post_code"] == post_code
            ):
                return True
        return False

    def count_customer_occurrences(self, first_name: str) -> int:
        """Считает, сколько клиентов с данным именем присутствует."""
        return self.get_first_names().count(first_name)

    def delete_customer_by_first_name(self, first_name: str) -> bool:
        """Удаляет первого попавшегося клиента с указанным именем."""
        customers = self.get_customers()
        for customer in customers:
            if customer["first_name"] == first_name:
                try:
                    delete_button = customer["row_element"].find_element(By.TAG_NAME, "button")
                    delete_button.click()
                    self.wait.until(lambda _: first_name not in self.get_first_names())
                    return True
                except StaleElementReferenceException:
                    return first_name not in self.get_first_names()
        return False