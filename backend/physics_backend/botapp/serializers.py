from rest_framework import serializers
from django.contrib.auth.models import User
from .models import ChatMessage, PredefinedAnswer

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=4)
    email = serializers.EmailField(required=False)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def create(self, validated_data):
        user = User(username=validated_data["username"], email=validated_data.get("email", ""))
        user.set_password(validated_data["password"])
        user.save()
        return user

class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ["id", "user", "sender", "text", "timestamp"]
        read_only_fields = ["user", "timestamp"]

class PredefinedAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = PredefinedAnswer
        fields = ["id", "question", "keywords", "answer"]
