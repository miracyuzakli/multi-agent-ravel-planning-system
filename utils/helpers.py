"""
Yardımcı Fonksiyonlar
=====================
Genel amaçlı yardımcı fonksiyonlar.
"""

import re
from datetime import datetime, timedelta
from typing import List, Dict


def clean_text(text: str) -> str:
    """Metni temizler ve normalize eder"""
    # Fazla boşlukları temizle
    text = re.sub(r'\s+', ' ', text)
    # Başındaki ve sonundaki boşlukları temizle
    text = text.strip()
    return text


def truncate_text(text: str, max_length: int = 500) -> str:
    """Metni belirtilen uzunlukta keser"""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def extract_urls(text: str) -> List[str]:
    """Metinden URL'leri çıkarır"""
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    urls = re.findall(url_pattern, text)
    return urls


def format_currency(amount: float, currency: str = "USD") -> str:
    """Para birimini formatlar"""
    currency_symbols = {
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "TRY": "₺",
        "JPY": "¥"
    }
    
    symbol = currency_symbols.get(currency, currency)
    return f"{symbol}{amount:,.2f}"


def calculate_nights(start_date: str, end_date: str) -> int:
    """Gece sayısını hesaplar"""
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    return (end - start).days


def get_season(date_str: str) -> str:
    """Tarihin hangi mevsimde olduğunu döndürür (Kuzey Yarımküre için)"""
    date = datetime.strptime(date_str, "%Y-%m-%d")
    month = date.month
    
    if month in [12, 1, 2]:
        return "Kış"
    elif month in [3, 4, 5]:
        return "İlkbahar"
    elif month in [6, 7, 8]:
        return "Yaz"
    else:
        return "Sonbahar"


def validate_date_format(date_str: str) -> bool:
    """Tarih formatını kontrol eder"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def get_day_name_turkish(date_str: str) -> str:
    """Tarihin Türkçe gün adını döndürür"""
    days_tr = {
        0: "Pazartesi",
        1: "Salı", 
        2: "Çarşamba",
        3: "Perşembe",
        4: "Cuma",
        5: "Cumartesi",
        6: "Pazar"
    }
    
    date = datetime.strptime(date_str, "%Y-%m-%d")
    return days_tr[date.weekday()]


def estimate_reading_time(text: str) -> int:
    """Okuma süresini tahmin eder (dakika)"""
    words = len(text.split())
    # Ortalama okuma hızı: 200 kelime/dakika
    minutes = words / 200
    return max(1, round(minutes))


def create_slug(text: str) -> str:
    """URL-friendly slug oluşturur"""
    # Türkçe karakterleri dönüştür
    turkish_map = {
        'ç': 'c', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ş': 's', 'ü': 'u',
        'Ç': 'C', 'Ğ': 'G', 'İ': 'I', 'Ö': 'O', 'Ş': 'S', 'Ü': 'U'
    }
    
    for turkish, english in turkish_map.items():
        text = text.replace(turkish, english)
    
    # Küçük harfe çevir
    text = text.lower()
    
    # Alfanumerik olmayan karakterleri tire ile değiştir
    text = re.sub(r'[^a-z0-9]+', '-', text)
    
    # Başındaki ve sonundaki tireleri kaldır
    text = text.strip('-')
    
    return text


def group_by_category(items: List[Dict], category_key: str) -> Dict[str, List[Dict]]:
    """Liste öğelerini kategoriye göre gruplar"""
    grouped = {}
    for item in items:
        category = item.get(category_key, "Diğer")
        if category not in grouped:
            grouped[category] = []
        grouped[category].append(item)
    return grouped


def calculate_average(numbers: List[float]) -> float:
    """Ortalama hesaplar"""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def format_list_markdown(items: List[str], ordered: bool = False) -> str:
    """Listeyi Markdown formatında döndürür"""
    if ordered:
        return "\n".join([f"{i+1}. {item}" for i, item in enumerate(items)])
    else:
        return "\n".join([f"- {item}" for item in items])


def merge_dicts_deep(dict1: Dict, dict2: Dict) -> Dict:
    """İki sözlüğü derin birleştirme yapar"""
    result = dict1.copy()
    
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts_deep(result[key], value)
        else:
            result[key] = value
    
    return result


def safe_get(dictionary: Dict, *keys, default=None):
    """Güvenli nested dictionary erişimi"""
    current = dictionary
    for key in keys:
        if isinstance(current, dict):
            current = current.get(key)
            if current is None:
                return default
        else:
            return default
    return current if current is not None else default


def percentage(part: float, whole: float) -> float:
    """Yüzde hesaplar"""
    if whole == 0:
        return 0.0
    return round((part / whole) * 100, 2)


def format_file_size(size_bytes: int) -> str:
    """Dosya boyutunu formatlar"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"