# Вісник — інформаційний портал на Django

Навчальний проєкт: клієнтська частина, адмін-панель, зворотний зв'язок, авторизація.

## Запуск (Windows)

```bat
cd mysite
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations main
python manage.py migrate
python manage.py createsuperuser
python manage.py seed
python manage.py runserver
```

Linux / macOS: замість `venv\Scripts\activate` використайте `source venv/bin/activate`.

Після запуску:

| Адреса | Призначення |
|---|---|
| http://127.0.0.1:8000/ | головна сторінка |
| http://127.0.0.1:8000/articles/ | список статей з пошуком і пагінацією |
| http://127.0.0.1:8000/contact/ | форма зворотного зв'язку |
| http://127.0.0.1:8000/register/ | реєстрація |
| http://127.0.0.1:8000/login/ | вхід |
| http://127.0.0.1:8000/admin/ | адмін-панель |

`python manage.py seed` додає 5 тестових статей (необов'язково — можна додати свої через адмінку).

## Тести

```bat
python manage.py test
```

## Структура

```
mysite/
├── manage.py
├── requirements.txt
├── mysite/            # налаштування проєкту (settings.py, urls.py)
├── main/              # застосунок: models, views, forms, admin, tests
│   └── management/commands/seed.py
├── templates/         # base.html, index.html, article_*.html, contact.html, login.html, register.html
└── static/css/style.css   # власний дизайн поверх Bootstrap 5
```

## Відповідність завданню

| Пункт методички | Де реалізовано |
|---|---|
| Етап 4: встановлення | `requirements.txt`, `manage.py`, `mysite/` |
| Етап 5: додаток `main`, `index`, шаблон, Bootstrap | `main/views.py`, `templates/`, CDN Bootstrap 5 |
| Етап 6: модель `Article`, admin, міграції | `main/models.py`, `main/admin.py` |
| Самостійно 1: власний дизайн | `static/css/style.css`, `templates/base.html` |
| Самостійно 2: зворотний зв'язок | модель `Feedback`, `ContactForm`, `/contact/` |
| Самостійно 3: авторизація | `/login/`, `/register/`, вихід у навігації |
| Самостійно 4–5: БД і звіт | `REPORT.md` |
