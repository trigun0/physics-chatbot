from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # Auth
    path("register/", views.RegisterView.as_view(), name="register"),
    path("login/", TokenObtainPairView.as_view(), name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="refresh"),
    path("logout/", views.LogoutView.as_view(), name="logout"),

    # Chat
    path("history/", views.ChatHistoryView.as_view(), name="chat_history"),
    path("message/", views.ChatMessageView.as_view(), name="chat_message"),

    # Predefined answers list (optional)
    path("answers/", views.PredefinedAnswerListView.as_view(), name="predefined_answers"),
]
