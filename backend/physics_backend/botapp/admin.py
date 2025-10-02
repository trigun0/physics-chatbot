from django.contrib import admin
from .models import ChatMessage, PredefinedAnswer

@admin.register(PredefinedAnswer)
class PredefinedAnswerAdmin(admin.ModelAdmin):
    list_display = ("id", "question")
    search_fields = ("question", "keywords", "answer")

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "sender", "timestamp")
    list_filter = ("sender", "timestamp")
    search_fields = ("user__username", "text")
