from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
import datetime

def display_day(request):
    today = datetime.date.today()
    day_name = today.strftime("%A")
    return HttpResponse(f"Today is (Сегодня): {day_name}")