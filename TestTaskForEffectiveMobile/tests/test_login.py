import pytest
import allure
from pages.login_page import LoginPage


@allure.epic("Тестирование авторизации")
@allure.feature("Сценарии входа на SauceDemo")
class TestLogin:

    @allure.title("Успешный логин")
    @allure.description("Проверка авторизации с валидными данными (standard_user)")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_success_login(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Проверка корректности URL и отображения элементов (по ТЗ)
        assert "inventory.html" in page.url, "URL не изменился после успешного входа"
        assert login_page.is_header_visible(), "Заголовок 'Products' не отображается"

    @allure.title("Логин с неверным паролем")
    @allure.severity(allure.severity_level.NORMAL)
    def test_wrong_password(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("standard_user", "wrong_password")

        # Проверка сообщения об ошибке
        error_text = login_page.get_error_text()
        assert "Username and password do not match" in error_text
        assert "inventory.html" not in page.url

    @allure.title("Логин заблокированного пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")

        error_text = login_page.get_error_text()
        assert "Sorry, this user has been locked out" in error_text

    @allure.title("Логин с пустыми полями")
    @allure.severity(allure.severity_level.MINOR)
    def test_empty_fields(self, page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("", "")

        error_text = login_page.get_error_text()
        assert "Username is required" in error_text

    @allure.title("Логин пользователя performance_glitch_user")
    @allure.description("Проверка входа при наличии искусственных задержек на сайте")
    @allure.severity(allure.severity_level.NORMAL)
    def test_performance_glitch_user(self, page):
        login_page = LoginPage(page)

        login_page.open()
        # В Playwright не нужно ставить time.sleep(),
        # так как он по умолчанию ждет до 30 секунд (встроенный wait)
        login_page.login("performance_glitch_user", "secret_sauce")

        # Проверяем, что в итоге переход состоялся
        assert "inventory.html" in page.url
        assert login_page.is_header_visible()
