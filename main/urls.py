from django.contrib.auth import views as auth_views
from django.contrib import admin
from django.urls import path, include
from two_factor.urls import urlpatterns as tf_urls
from two_factor.admin import AdminSiteOTPRequired
from django.views.generic import RedirectView

from . import views
from .forms import LoginForm

admin.site.__class__ = AdminSiteOTPRequired

urlpatterns = [
    path("api/chat/", views.chat_api, name="chat_api"),
    path("", include(tf_urls)),
    path("admin/", admin.site.urls),    
    path("", views.index, name="index"),
    path("articles/", views.article_list, name="article_list"),
    path("articles/<int:pk>/", views.article_detail, name="article_detail"),
    path("contact/", views.contact, name="contact"),
    path("register/", views.register, name="register"),
    path("login/", RedirectView.as_view(pattern_name="two_factor:login", query_string=True), name="login"),    
    # path(
    #     "login/",
    #     auth_views.LoginView.as_view(template_name="login.html", authentication_form=LoginForm),
    #     name="login",
    # ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("news/", views.news_list, name="news"),    
]
