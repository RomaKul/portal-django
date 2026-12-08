from django.contrib import admin

from .models import Article, Feedback, News


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "date")
    search_fields = ("title", "content")
    date_hierarchy = "date"


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created",)

 
admin.site.register(News)