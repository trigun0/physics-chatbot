from difflib import SequenceMatcher
from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .models import ChatMessage, PredefinedAnswer
from .serializers import ChatMessageSerializer, UserSerializer, PredefinedAnswerSerializer

# Utility: find best predefined answer for a query
def find_best_answer(query_text):
    q = (query_text or "").strip().lower()
    if not q:
        return None

    answers = list(PredefinedAnswer.objects.all())
    if not answers:
        return None

    # 1) exact question match
    for a in answers:
        if a.question.strip().lower() == q:
            return a.answer

    # 2) keyword match (keywords field)
    for a in answers:
        for kw in a.keywords_list():
            if kw and kw in q:
                return a.answer

    # 3) partial substring match in question text
    for a in answers:
        if a.question.strip().lower() in q or q in a.question.strip().lower():
            return a.answer

    # 4) fuzzy similarity on the question strings
    best = None
    best_score = 0.0
    for a in answers:
        score = SequenceMatcher(None, q, a.question.strip().lower()).ratio()
        if score > best_score:
            best_score = score
            best = a
    if best_score >= 0.55:  # threshold — adjust if needed
        return best.answer

    # Nothing matched
    return None


# Register new users
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


# Logout view (blacklist refresh token)
class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        refresh = request.data.get("refresh")
        if not refresh:
            return Response({"error": "Refresh token required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
            return Response({"message": "Logged out successfully"})
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# Return logged-in user's chat history
class ChatHistoryView(generics.ListAPIView):
    serializer_class = ChatMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ChatMessage.objects.filter(user=self.request.user).order_by("timestamp")


# POST /api/message/ - save user message, lookup stored answer, save bot message, return both
class ChatMessageView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        user = request.user
        text = (request.data.get("text") or "").strip()
        if not text:
            return Response({"error": "Text is required"}, status=status.HTTP_400_BAD_REQUEST)

        # Save user's message
        user_msg = ChatMessage.objects.create(user=user, sender="user", text=text)

        # Lookup stored definition/answer
        bot_reply_text = find_best_answer(text)
        if not bot_reply_text:
            # If nothing found, fallback short message
            bot_reply_text = f"Sorry — I don't have a short definition for '{text}'."

        # Save bot reply
        bot_msg = ChatMessage.objects.create(user=user, sender="bot", text=bot_reply_text)

        return Response({
            "user_message": ChatMessageSerializer(user_msg).data,
            "bot_message": ChatMessageSerializer(bot_msg).data,
        })


# Optional: list all predefined answers (for admin-facing or frontend sidebar)
class PredefinedAnswerListView(generics.ListAPIView):
    queryset = PredefinedAnswer.objects.all().order_by("question")
    serializer_class = PredefinedAnswerSerializer
    permission_classes = [permissions.IsAuthenticated]
