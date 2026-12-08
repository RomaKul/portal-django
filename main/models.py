from django.db import models


class Article(models.Model):
    title = models.CharField("Заголовок", max_length=100)
    content = models.TextField("Текст")
    date = models.DateTimeField("Дата публікації", auto_now_add=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = "Стаття"
        verbose_name_plural = "Статті"

    def __str__(self):
        return self.title


class Feedback(models.Model):
    """Повідомлення з форми зворотного зв'язку."""

    name = models.CharField("Ім'я", max_length=60)
    email = models.EmailField("Email")
    message = models.TextField("Повідомлення")
    created = models.DateTimeField("Надіслано", auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "Повідомлення"
        verbose_name_plural = "Зворотний зв'язок"

    def __str__(self):
        return f"{self.name} ({self.email})"

 
class News(models.Model):
    title = models.CharField(max_length=150)
    content = models.TextField()
    author = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        verbose_name = "Новина"
        verbose_name_plural = "Новини"
        ordering = ["-date"]
 
    def __str__(self):
        return self.title