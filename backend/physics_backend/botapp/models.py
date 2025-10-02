from django.db import models
from django.contrib.auth.models import User

class PredefinedAnswer(models.Model):
    """
    Predefined short physics Q/A entries.
    - question: canonical question text (short)
    - keywords: comma-separated keywords to match queries quickly
    - answer: short definition/answer text
    """
    question = models.CharField(max_length=200, unique=True)
    keywords = models.CharField(max_length=500, blank=True, help_text="Comma-separated keywords")
    answer = models.TextField()

    def keywords_list(self):
        return [k.strip().lower() for k in (self.keywords or "").split(",") if k.strip()]

    def __str__(self):
        return self.question


class ChatMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="chat_messages")
    sender = models.CharField(max_length=10, choices=[("user", "User"), ("bot", "Bot")])
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["timestamp"]

    def __str__(self):
        return f"{self.user.username} - {self.sender}: {self.text[:30]}"
