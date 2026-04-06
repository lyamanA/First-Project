from django.urls import path
from . import views

urlpatterns = [
    path('', views.display_day, name='day_of_week'),
]