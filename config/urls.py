from django.contrib import admin
from django.urls import path
from chatbot.views import chatbot_api, home

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/chat/', chatbot_api),
]
