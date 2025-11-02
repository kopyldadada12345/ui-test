import pytest

from src.pages.manager_page import ManagerPage


@pytest.mark.ui
# def test_sort_customers_by_first_name(driver, base_url):
#     manager_page = ManagerPage(driver).open_page(base_url)
#     customers_page = manager_page.go_to_customers()
#
#     names_before = customers_page.get_first_names()
#     assert len(names_before) >= 2, "Для проверки сортировки требуется минимум два клиента"
#
#     customers_page.sort_by_first_name()
#     names_after = customers_page.get_first_names()
#
#     sorted_reference = sorted(names_after, key=lambda x: x.lower())
#     assert names_after == sorted_reference, "Список имён не отсортирован по возрастанию"

def test_sort_customers_by_first_name(driver, base_url):
    manager_page = ManagerPage(driver).open_page(base_url)
    customers_page = manager_page.go_to_customers()

    names_before = customers_page.get_first_names()
    assert len(names_before) >= 2, "Для проверки сортировки требуется минимум два клиента"

    names_after = customers_page.sort_by_first_name(order="asc")
    expected = sorted(names_before, key=lambda x: x.lower())

    assert names_after == expected, "Список имён не отсортирован по возрастанию"