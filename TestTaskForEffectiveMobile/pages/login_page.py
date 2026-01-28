import allure
from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        # Передаем объект страницы Playwright в класс
        self.page = page

        # Локаторы (используем data-test атрибуты, так как это лучшая практика)
        self._username_field = page.locator("[data-test='username']")
        self._password_field = page.locator("[data-test='password']")
        self._login_button = page.locator("[data-test='login-button']")
        self._error_message = page.locator("[data-test='error']")
        self._header_title = page.locator(".title")  # Элемент, который появляется после логина

    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.page.goto("https://www.saucedemo.com")

    @allure.step("Ввести логин: {username}")
    def enter_username(self, username: str):
        self._username_field.fill(username)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        # Пароль не логируем в allure для безопасности, просто заполняем
        self._password_field.fill(password)

    @allure.step("Нажать кнопку Login")
    def click_login(self):
        self._login_button.click()

    @allure.step("Выполнить вход в систему")
    def login(self, username, password):
        """Общий метод для быстрого логина одной командой"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Получить текст ошибки")
    def get_error_text(self) -> str:
        # Ждем появления сообщения об ошибке и возвращаем текст
        return self._error_message.text_content()

    @allure.step("Проверить отображение заголовка страницы после входа")
    def is_header_visible(self) -> bool:
        return self._header_title.is_visible()
