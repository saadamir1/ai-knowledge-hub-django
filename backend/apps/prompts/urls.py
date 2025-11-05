from django.urls import path
from . import views

urlpatterns = [
    path('sessions/', views.PromptSessionListView.as_view(), name='session-list'),
    path('sessions/<int:pk>/', views.PromptSessionDetailView.as_view(), name='session-detail'),
    path('sessions/<int:pk>/queries/', views.session_queries, name='session-queries'),
    path('ask/', views.ask_question, name='ask-question'),
    path('summarize/<int:pk>/', views.summarize_document, name='summarize-document'),
]