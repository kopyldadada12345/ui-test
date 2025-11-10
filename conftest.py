
import os
import allure
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--base-url",
        action="store",
        default="https://www.globalsqa.com",  # ← только домен!
        help="Базовый URL тестируемого приложения",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск браузера в headless-режиме",
    )


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    return pytestconfig.getoption("--base-url").rstrip("/")


@pytest.fixture(scope="session")
def chrome_driver_path() -> str:
    """
    Один раз за сессию скачивает (или берёт из кеша) ChromeDriver и выдаёт путь к бинарнику.
    """
    return ChromeDriverManager().install()


@pytest.fixture
def driver(chrome_driver_path: str, pytestconfig: pytest.Config):
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    if pytestconfig.getoption("--headless") or os.getenv("CI", "false").lower() == "true":
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")

    service = Service(executable_path=chrome_driver_path)
    driver_instance = webdriver.Chrome(service=service, options=options)

    yield driver_instance
    driver_instance.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        driver_instance = item.funcargs.get("driver")
        if driver_instance:
            allure.attach(
                driver_instance.get_screenshot_as_png(),
                name=f"screenshot_on_failure_{report.when}",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                driver_instance.page_source,
                name=f"page_source_on_failure_{report.when}",
                attachment_type=allure.attachment_type.XML,
            )