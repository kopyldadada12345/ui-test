import pytest
import math

from src.pages.manager_page import ManagerPage


@pytest.mark.ui
def test_delete_customer_closest_to_average_length(driver, base_url):
    manager_page = ManagerPage(driver).open_page(base_url)
    customers_page = manager_page.go_to_customers()

    customers = customers_page.get_customers()
    assert customers, "Таблица Customers не должна быть пустой"
    names = [c["first_name"] for c in customers if c["first_name"]]

    assert len(names) >= 1, "Не найдено имён клиентов"

    lengths = [len(name) for name in names]
    average_length = sum(lengths) / len(lengths)

    target_name = min(
        names,
        key=lambda name: (abs(len(name) - average_length), names.index(name))
    )

    initial_occurrence = customers_page.count_customer_occurrences(target_name)
    assert initial_occurrence >= 1, "Имя для удаления не найдено"

    deletion_result = customers_page.delete_customer_by_first_name(target_name)
    assert deletion_result, f"Не удалось удалить клиента с именем {target_name}"

    updated_occurrence = customers_page.count_customer_occurrences(target_name)
    assert updated_occurrence == initial_occurrence - 1, "Количество клиентов с заданным именем не уменьшилось"