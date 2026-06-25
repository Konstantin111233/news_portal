from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from datetime import date
from .forms import NewsForm
from .utils import load_news, save_news

def home_view(request):
    news_list = load_news()
    news_list.sort(key=lambda x: x.get('date', ''), reverse=True)
    today = date.today().isoformat()
    context = {
        'news_list': news_list,
        'today': today,
    }
    return render(request, 'home.html', context)

def news_detail_view(request, news_id):
    news_list = load_news()
    news_item = None
    for item in news_list:
        if item.get('id') == news_id:
            news_item = item
            break
    if news_item is None:
        raise Http404("Новость не найдена")
    return render(request, 'news_detail.html', {'news': news_item})

def add_news_view(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            news_list = load_news()
            max_id = max((item['id'] for item in news_list), default=0)
            new_id = max_id + 1

            new_news = {
                'id': new_id,
                'title': form.cleaned_data['title'],
                'summary': form.cleaned_data['summary'],
                'content': form.cleaned_data['content'],
                'date': date.today().isoformat(),  # автоматическая дата
            }
            news_list.append(new_news)
            save_news(news_list)
            return redirect('news_app:success')
    else:
        form = NewsForm()

    return render(request, 'add_news.html', {'form': form})

def success_view(request):
    return render(request, 'success.html')
