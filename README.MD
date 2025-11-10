# UI Autotests 

Проект содержит автоматизированные UI-тесты для банковского приложения GlobalSQA, написанные на Python с использованием Selenium WebDriver и pytest.

## Описание проекта

Проект автоматизирует тестирование функциональности менеджера банковского приложения, включая:
- Создание клиентов с генерацией тестовых данных по специфической логике
- Сортировку клиентов по имени
- Удаление клиентов с использованием алгоритма вычисления среднего арифметического длины имен

##  Cтек

- **Язык программирования**: Python 3.10
- **Тестовый фреймворк**: pytest
- **Браузер**: Chrome
- **Selenium WebDriver**: 4.13+
- **Менеджер зависимостей**: pip
- **Отчеты**: Allure Report / pytest-html
- **CI/CD**: GitHub Actions

## Структура проекта
PythonProject/
src/
├── pages/
│ ├── init.py
│ ├── add_customer_page.py
│ ├── base_page.py
│ ├── customers_page.py
│ └── manager_page.py
├── utils/
│ ├── init.py
│ └── data_generators.py
tests/
├── test_data/
│ ├── init.py
│ └── test_cases.md
├── init.py
├── conftest.py
├── test_add_customer.py
├── test_delete_customer.py
├── test_sort_customers.py
├── test.md
pytest.ini
requirements.txt
README.md


## Быстрый старт

### Предварительные требования
1. selenium==4.19.0
2. webdriver-manager==4.0.1
3. pytest==7.4.4
4. pytest-xdist==3.5.0
5. allure-pytest==2.13.5

### Установка и запуск
1. **Клонируйте репозиторий**:
   ```bash
   git clone <repository-url>
   cd ui-autotests-python
Создайте виртуальное окружение:
venv\Scripts\activate  (Windows)
Установите зависимости:

bash
pip install -r requirements.txt
Запустите тесты:

bash
# Все тесты
pytest

# С HTML отчетом
pytest --html=report.html

# С Allure отчетом
pytest --alluredir=allure-results
allure serve allure-results

# Параллельный запуск
pytest -n auto

Подробные тест-кейсы находятся в файле test-cases.md. Основные сценарии:

1. Создание клиента (Add Customer)
Генерация Post Code из 10 цифр
Генерация First Name на основе Post Code по специальному алгоритму
Валидация успешного создания клиента

2. Сортировка клиентов по имени (First Name)
Проверка сортировки по возрастанию и убыванию
Валидация корректности порядка отображения

3. Удаление клиента
Вычисление среднего арифметического длины имен
Поиск и удаление клиента с длиной имени, наиболее близкой к среднему

