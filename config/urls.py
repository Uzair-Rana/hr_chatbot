# config/urls.py - THIS MUST BE CORRECT

from django.contrib import admin
from django.urls import path, include

# ❌ ENSURE THIS LINE IS DELETED or commented out: from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line correctly routes to your chat_app's URL file
    path('', include('chatbot.urls')),
]