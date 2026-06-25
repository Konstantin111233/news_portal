import json
import os
from django.conf import settings

NEWS_FILE = os.path.join(settings.BASE_DIR, 'news_app', 'data', 'news.json')

def load_news():
    """Загружает список новостей из JSON-файла."""
    if not os.path.exists(NEWS_FILE):
        return []
    with open(NEWS_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_news(news_list):
    """Сохраняет список новостей в JSON-файл."""
    with open(NEWS_FILE, 'w', encoding='utf-8') as f:
        json.dump(news_list, f, ensure_ascii=False, indent=2)