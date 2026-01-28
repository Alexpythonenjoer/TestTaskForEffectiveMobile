# Используем официальный образ Python 3.10
FROM python:3.10-slim

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Устанавливаем системные зависимости для работы браузеров (нужны для Playwright)
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Копируем файл с зависимостями
COPY requirements.txt .

# Устанавливаем зависимости Python
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем браузер Chromium и его системные зависимости (библиотеки)
RUN playwright install chromium
RUN playwright install-deps chromium

# Копируем весь проект в контейнер
COPY . .

# Создаем папку для отчетов Allure
RUN mkdir -p allure-results

# Команда запуска тестов.
# --alluredir указывает, куда складывать данные для отчета.
# --headed нельзя использовать в Docker без виртуального дисплея, поэтому тесты идут в headless режиме.
CMD ["pytest", "--alluredir=allure-results"]
