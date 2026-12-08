from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Article, News
from . import chatbot
import os
 
CORS_ORIGINS = {o for o in os.environ.get(
    "CORS_ORIGINS", "http://localhost,http://127.0.0.1").split(",") if o}
# CORS_ORIGINS = {"http://localhost", "http://127.0.0.1"}
 
@require_GET
def chat_api(request):
    query = request.GET.get("q", "").strip()[:200]
    docs = []
    for a in Article.objects.all():
        docs.append({"title": a.title, "content": a.content, "kind": "Стаття",
                     "url": request.build_absolute_uri(f"/articles/{a.pk}/")})
    for n in News.objects.all():
        docs.append({"title": n.title, "content": n.content, "kind": "Новина",
                     "url": request.build_absolute_uri("/news/")})
    response = JsonResponse(chatbot.make_answer(query, docs),
                            json_dumps_params={"ensure_ascii": False})
    origin = request.headers.get("Origin")
    if origin in CORS_ORIGINS:
        response["Access-Control-Allow-Origin"] = origin
        response["Vary"] = "Origin"
    return response

from django.contrib import messages
from django.contrib.auth import login
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm, RegisterForm
from .models import Article
from .models import News

def news_list(request):
    news = News.objects.all()
    return render(request, "news.html", {"news": news})

def index(request):
    articles = list(Article.objects.all()[:4])
    context = {
        "lead": articles[0] if articles else None,
        "others": articles[1:],
    }
    return render(request, "index.html", context)


def article_list(request):
    query = request.GET.get("q", "").strip()
    articles = Article.objects.all()
    if query:
        articles = articles.filter(Q(title__icontains=query) | Q(content__icontains=query))
    page = Paginator(articles, 6).get_page(request.GET.get("page"))
    return render(request, "article_list.html", {"page": page, "query": query})


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, "article_detail.html", {"article": article})


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Дякуємо! Ваше повідомлення надіслано.")
        return redirect("contact")
    return render(request, "contact.html", {"form": form})


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Реєстрація пройшла успішно.")
        return redirect("index")
    return render(request, "register.html", {"form": form})
