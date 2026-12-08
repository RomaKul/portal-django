from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Article, Feedback


class PortalTests(TestCase):
    def setUp(self):
        self.article = Article.objects.create(title="Тест", content="Зміст статті")

    def test_index_page(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тест")

    def test_article_list_and_search(self):
        Article.objects.create(title="Інша", content="Нічого спільного")
        response = self.client.get(reverse("article_list"), {"q": "Зміст"})
        self.assertContains(response, "Тест")
        self.assertNotContains(response, "Інша")

    def test_article_detail(self):
        response = self.client.get(reverse("article_detail", args=[self.article.pk]))
        self.assertEqual(response.status_code, 200)

    def test_article_detail_404(self):
        response = self.client.get(reverse("article_detail", args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("contact"),
            {"name": "Іван", "email": "ivan@example.com", "message": "Привіт!"},
        )
        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(Feedback.objects.count(), 1)

    def test_contact_form_invalid(self):
        response = self.client.post(reverse("contact"), {"name": "", "email": "bad", "message": ""})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Feedback.objects.count(), 0)

    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "student",
                "email": "s@example.com",
                "password1": "Str0ng-pass-123",
                "password2": "Str0ng-pass-123",
            },
        )
        self.assertRedirects(response, reverse("index"))
        self.assertTrue(User.objects.filter(username="student").exists())

    def test_login_and_logout(self):
        User.objects.create_user("user1", password="Str0ng-pass-123")
        response = self.client.post(reverse("login"), {"username": "user1", "password": "Str0ng-pass-123"})
        self.assertRedirects(response, reverse("index"))
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("index"))

    def test_login_wrong_password(self):
        User.objects.create_user("user1", password="Str0ng-pass-123")
        response = self.client.post(reverse("login"), {"username": "user1", "password": "wrong"})
        self.assertEqual(response.status_code, 200)
