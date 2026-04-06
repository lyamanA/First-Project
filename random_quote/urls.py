from django.urls import path
from . import views

urlpatterns = [
    path('', views.display_quote, name='random_quote'),
]