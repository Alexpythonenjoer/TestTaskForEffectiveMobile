import pytest
import allure
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    """
    Фикстура для инициализации браузера и страницы перед каждым тестом.
    scope='function' означает, что для каждого теста будет открыто чистое окно.
    """
    with sync_playwright() as p:
        # Запуск браузера (headless=True для Docker и CI)
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        yield page  # Здесь выполнение переходит в сам тест

        # После завершения теста закрываем всё
        page.close()
        context.close()
        browser.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Хук для Allure: автоматически делает скриншот, если тест упал.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        # Пытаемся найти фикстуру 'page' в упавшем тесте
        page = item.funcargs.get('page')
        if page:
            screenshot_path = f"screenshots/{item.name}.png"
            allure.attach(
                page.screenshot(full_page=True),
                name="Screenshot on Failure",
                attachment_type=allure.attachment_type.PNG
            )
