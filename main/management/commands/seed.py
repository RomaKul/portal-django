from django.core.management.base import BaseCommand

from main.models import Article

SAMPLES = [
    ("Що таке Django і навіщо він потрібен",
     "Django — високорівневий веб-фреймворк на Python, який дозволяє швидко створювати безпечні та підтримувані сайти.\n\nУ ньому вже є ORM, адміністративна панель, система авторизації та шаблонізатор."),
    ("Архітектура MTV простими словами",
     "Model відповідає за дані, Template — за відображення, View — за логіку обробки запиту.\n\nТакий поділ полегшує підтримку й тестування проєкту."),
    ("Як працюють міграції",
     "Міграції — це історія змін схеми бази даних. Команда makemigrations створює файли міграцій, а migrate застосовує їх до бази."),
    ("Адмін-панель без жодного рядка HTML",
     "Після реєстрації моделі в admin.py Django автоматично будує форми для додавання, редагування та пошуку записів."),
    ("Навіщо потрібне віртуальне середовище",
     "Віртуальне середовище ізолює залежності проєкту, тому різні проєкти не конфліктують між собою версіями бібліотек."),
]


class Command(BaseCommand):
    help = "Додає кілька тестових статей"

    def handle(self, *args, **options):
        for title, content in SAMPLES:
            Article.objects.get_or_create(title=title, defaults={"content": content})
        self.stdout.write(self.style.SUCCESS(f"Готово. Статей у базі: {Article.objects.count()}"))
