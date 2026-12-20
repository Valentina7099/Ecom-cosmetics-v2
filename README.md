# Ecom Cosmetics

Интернет-магазин косметики на Django.

## Стек

- Python 3.x
- Django 5.x
- SQLite (разработка) / PostgreSQL (продакшен)
- Bootstrap 5

## Быстрый старт

```bash
# 1. Клонировать репозиторий
git clone <url-репозитория>
cd ecom-cosmetics-v1

# 2. Создать и активировать виртуальное окружение
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Применить миграции
python manage.py migrate

# 5. Создать суперпользователя
python manage.py createsuperuser

# 6. Запустить сервер
python manage.py runserver
```

Открыть: http://127.0.0.1:8000/

## Структура

- `catalog/` — главная страница (каталог товаров), категории, карточки
- `cart/` — корзина
- `orders/` — оформление заказов
- `users/` — регистрация и профиль

## Функционал

- Каталог косметики с категориями и фильтрами
- Карточка товара
- Корзина
- Оформление заказа
- Регистрация / вход

## Лицензия

MIT