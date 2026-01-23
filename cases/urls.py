from django.urls import path
from .views import today_cases

urlpatterns = [
    path('api/today-cases/', today_cases),
]
