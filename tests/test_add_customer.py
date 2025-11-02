import pytest

from src.pages.manager_page import ManagerPage
from src.utils.data_generators import (
    generate_post_code,
    generate_first_name_from_post_code,
    generate_last_name,
)


@pytest.mark.ui
def test_add_customer(driver, base_url):
    manager_page = ManagerPage(driver).open_page(base_url)
    add_customer_page = manager_page.go_to_add_customer()

    post_code = generate_post_code()
    first_name = generate_first_name_from_post_code(post_code)
    last_name = generate_last_name()

    alert_text = add_customer_page.create_customer(first_name, last_name, post_code)

    assert "Customer added successfully" in alert_text, "Ожидаем сообщение об успешном создании клиента"

    customers_page = manager_page.go_to_customers()
    assert customers_page.is_customer_present(first_name, last_name, post_code), (
        "Созданный клиент отсутствует в таблице Customers"
    )