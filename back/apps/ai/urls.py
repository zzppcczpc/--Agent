"""
AI 服务路由
"""
from django.urls import path
from .views import AIChatView, AIAssistantView

urlpatterns = [
    path('chat', AIChatView.as_view(), name='ai_chat'),
    path('assistant', AIAssistantView.as_view(), name='ai_assistant'),
]
