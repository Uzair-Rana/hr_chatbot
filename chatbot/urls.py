# chat_app/urls.py - CORRECTED

from django.urls import path
from . import views # We import the views module to access the functions

urlpatterns = [
    # 👈 ADD THIS LINE: This maps the root path (/) to your HTML rendering function
    path('', views.chat_interface, name='chat_interface'),

    # Keep your existing API path
    path('api/chat/', views.chatbot_api, name='chatbot_api'),
]