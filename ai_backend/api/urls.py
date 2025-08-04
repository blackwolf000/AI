from django.urls import path
from .views import AIQueryAPIView, IndexView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('query/', AIQueryAPIView.as_view(), name='ai-query'),
]
