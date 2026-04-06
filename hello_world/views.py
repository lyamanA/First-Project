from django.shortcuts import render

# Create your views here.
# First-Project/hello_world/views.py
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello, World!")