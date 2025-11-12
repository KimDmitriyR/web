import requests
from django.shortcuts import render
from .models import News
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import redirect

API_KEY = "EaQDgO0ZYaegrMxBcO9L4g==9Rzh0bmNVm0ghuVQ"

def index(request):
    price_data = None
    error = None
    crypto_name = request.GET.get('crypto')

    if crypto_name:
        url = f'https://api.api-ninjas.com/v1/cryptoprice?symbol={crypto_name.upper()}'
        headers = {'X-Api-Key': API_KEY}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            if "price" in data:
                price_data = data
            else:
                error = "Криптовалюта не найдена. Проверьте символ (например: BTC, ETH)."
        else:
            error = "Ошибка при запросе к API."

    return render(request, 'crypto/index.html', {'price_data': price_data, 'error': error})

def news(request):
    """Новости из базы данных"""
    all_news = News.objects.all()
    return render(request, 'crypto/news.html', {"news": all_news})


def about(request):
    """Страница О сайте"""
    return render(request, 'crypto/about.html')

def register(request):
    """Регистрация нового пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'crypto/register.html', {'form': form})