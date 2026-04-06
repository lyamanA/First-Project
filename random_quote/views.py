from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
import random

def display_quote(request):
    quotes = [
        "Beautiful is better than ugly. (Красивое лучше, чем уродливое.)",
        "Explicit is better than implicit. (Явное лучше, чем неявное.)",
        "Simple is better than complex. (Простое лучше, чем сложное.)",
        "Complex is better than complicated. (Сложное лучше, чем запутанное.)",
        "Readability counts. (Читаемость имеет значение.)",
        "Code is like humor. When you have to explain it, it’s bad.— Cory House (Код как юмор. Если вам приходится его объяснять, он плох.)"
    ]
    random_quote = random.choice(quotes)
    return HttpResponse(f"Random quote(Случайная цитата): \"{random_quote}\"")