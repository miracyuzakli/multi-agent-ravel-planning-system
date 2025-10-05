# 🚀 Akıllı Seyahat Planlama Asistanı - Kurulum Rehberi

## 📁 Adım 1: Klasör Yapısını Oluşturun

Aşağıdaki klasör yapısını oluşturun:

```
travel-planner-assistant/
├── main.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── base/
│   ├── __init__.py
│   ├── agents.py
│   ├── models.py
│   └── prompts.py
├── utils/
│   ├── __init__.py
│   └── helpers.py
└── travel_plans/
    └── .gitkeep
```

### Terminal Komutları:

```bash
# Ana klasörü oluştur
mkdir travel-planner-assistant
cd travel-planner-assistant

# Alt klasörleri oluştur
mkdir base utils travel_plans

# Boş dosyaları oluştur
touch main.py requirements.txt .env.example .gitignore README.md
touch base/__init__.py base/agents.py base/models.py base/prompts.py
touch utils/__init__.py utils/helpers.py
touch travel_plans/.gitkeep
```

## 📝 Adım 2: Dosyaları Kopyalayın

Artifact'lardan aldığınız her dosyanın içeriğini ilgili dosyaya kopyalayın:

1. ✅ `requirements.txt` → requirements.txt dosyasına
2. ✅ `.env.example` → .env.example dosyasına
3. ✅ `base/models.py` → base/models.py dosyasına
4. ✅ `base/prompts.py` → base/prompts.py dosyasına
5. ✅ `base/agents.py` → base/agents.py dosyasına
6. ✅ `main.py` → main.py dosyasına
7. ✅ `utils/helpers.py` → utils/helpers.py dosyasına
8. ✅ `README.md` → README.md dosyasına
9. ✅ `base/__init__.py` ve `utils/__init__.py` → ilgili dosyalara
10. ✅ `.gitignore` → .gitignore dosyasına

## 🔑 Adım 3: API Anahtarlarını Alın

### OpenAI API Key

1. https://platform.openai.com/ adresine gidin
2. Sign up / Login yapın
3. API Keys bölümüne gidin
4. "Create new secret key" butonuna tıklayın
5. Anahtarı kopyalayın

### Exa API Key

1. https://exa.ai/ adresine gidin
2. Sign up yapın
3. Dashboard'a gidin
4. API Key'inizi kopyalayın

### Firecrawl API Key (Opsiyonel)

1. https://firecrawl.dev/ adresine gidin
2. Sign up yapın
3. API Key alın

## ⚙️ Adım 4: .env Dosyasını Oluşturun

```bash
# .env.example'ı kopyalayın
cp .env.example .env

# .env dosyasını düzenleyin
nano .env  # veya herhangi bir editör
```

`.env` dosyası içeriği:

```env
# OpenAI API Key (GPT-4o için gerekli)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx

# Exa API Key (Web araması için)
EXA_API_KEY=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx

# Firecrawl API Key (Web scraping için - opsiyonel)
FIRECRAWL_API_KEY=fc-xxxxxxxxxxxxxxxxxxxxx

# Model ayarları
MODEL_NAME=gpt-4o
TEMPERATURE=0.7

# Çıktı ayarları
OUTPUT_DIRECTORY=travel_plans
LANGUAGE=tr
```

## 🐍 Adım 5: Python Virtual Environment

### Windows:

```bash
# Virtual environment oluştur
python -m venv env

# Aktif et
env\Scripts\activate

# Başarılı olursa komut satırında (env) görünür
```

### Linux/Mac:

```bash
# Virtual environment oluştur
python3 -m venv env

# Aktif et
source env/bin/activate

# Başarılı olursa komut satırında (env) görünür
```

## 📦 Adım 6: Bağımlılıkları Kurun

```bash
# Tüm paketleri kur
pip install -r requirements.txt

# Kurulumu doğrula
pip list
```

Aşağıdaki paketler kurulmalı:
- ✅ openai
- ✅ pydantic
- ✅ python-dotenv
- ✅ requests
- ✅ exa-py
- ✅ firecrawl-py
- ✅ agno

## ✅ Adım 7: Kurulumu Test Edin

```bash
# Basit test
python -c "import openai; print('✅ OpenAI kurulu')"
python -c "import exa_py; print('✅ Exa kurulu')"
python -c "from base.models import TravelRequest; print('✅ Modüller çalışıyor')"
```

## 🚀 Adım 8: İlk Çalıştırma

### Test Modu (Örnek Seyahat):

```bash
python main.py
```

Açılan menüde:
- `2` tuşuna basın (Örnek seyahat planı)
- Program otomatik olarak Tokyo için örnek plan oluşturur

### Normal Kullanım:

```bash
python main.py
```

Açılan menüde:
- `1` tuşuna basın
- Sorulara cevap verin:
  - Destinasyon: `Paris, France`
  - Başlangıç tarihi: `2025-07-15`
  - Bitiş tarihi: `2025-07-22`
  - Kişi sayısı: `2`
  - Bütçe: `2` (Mid-range)
  - İlgi alanları: `culture, food, art`
  - Özel istekler: `Romantik yerler`

## 📋 Beklenen Çıktı

Program çalışırken şu adımları göreceksiniz:

```
🚀 Seyahat Planı Oluşturuluyor...
================================================================================
📍 Destinasyon: Paris, France
📅 Tarih: 2025-07-15 - 2025-07-22
👥 Kişi Sayısı: 2
💰 Bütçe: mid-range
================================================================================

🔬 Destination Research Agent çalışıyor...
  🔍 Arıyor: Paris France travel guide 2025
  🔍 Arıyor: Paris France tourist attractions
  ✅ Tamamlandı (15.32s)

💰 Budget Optimizer Agent çalışıyor...
  🔍 Arıyor: Paris France flight prices from Istanbul
  ✅ Tamamlandı (12.45s)

📅 Itinerary Creator Agent çalışıyor...
  ✅ Tamamlandı (18.76s)

🎭 Cultural Advisor Agent çalışıyor...
  ✅ Tamamlandı (10.23s)

⚕️ Safety Advisor Agent çalışıyor...
  ✅ Tamamlandı (9.87s)

📝 Final plan oluşturuluyor...

================================================================================
✅ Seyahat planı başarıyla oluşturuldu! (Toplam süre: 66.63s)
================================================================================

💾 Plan kaydedildi: travel_plans/Paris_France_20250105_143022.md
📄 Dosya boyutu: 47.32 KB
```

## 🎉 Başarılı Kurulum Kontrolü

Eğer aşağıdaki dosya oluşturulduysa başarılı demektir:

```bash
ls -lh travel_plans/

# Çıktı:
Paris_France_20250105_143022.md
```

Dosyayı açın ve içeriğini kontrol edin:

```bash
# Linux/Mac
cat travel_plans/Paris_France_20250105_143022.md | head -50

# Windows
type travel_plans\Paris_France_20250105_143022.md | more
```

## 🐛 Sorun Giderme

### Hata 1: ModuleNotFoundError

```
ModuleNotFoundError: No module named 'openai'
```

**Çözüm:**
```bash
pip install -r requirements.txt --upgrade
```

### Hata 2: API Key Eksik

```
❌ Eksik API anahtarları:
   - OPENAI_API_KEY
```

**Çözüm:**
- `.env` dosyasının olduğundan emin olun
- API anahtarlarının doğru olduğundan emin olun
- Boşluk bırakmayın: `OPENAI_API_KEY=sk-xxx` (doğru)

### Hata 3: Permission Denied (Linux/Mac)

```
Permission denied: 'travel_plans'
```

**Çözüm:**
```bash
chmod +x main.py
mkdir -p travel_plans
```

### Hata 4: Encoding Hatası (Windows)

```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Çözüm:**
Windows terminal'de:
```bash
chcp 65001
python main.py
```

### Hata 5: Exa API Rate Limit

```
❌ Exa arama hatası: Rate limit exceeded
```

**Çözüm:**
- Biraz bekleyin (free tier limiti)
- Veya Exa hesabınızı upgrade edin

## 📊 Performans Notları

| Agent | Ortalama Süre | API Çağrı Sayısı |
|-------|---------------|------------------|
| Destination Research | 12-18s | 5-6 Exa + 1 OpenAI |
| Budget Optimizer | 10-15s | 4-5 Exa + 1 OpenAI |
| Itinerary Creator | 15-20s | 1 OpenAI |
| Cultural Advisor | 8-12s | 3-4 Exa + 1 OpenAI |
| Safety Advisor | 8-12s | 3-4 Exa + 1 OpenAI |
| **TOPLAM** | **~60-80s** | **~20 Exa + 5 OpenAI** |

## 💰 Maliyet Tahmini

### GPT-4o (Input: $2.50/1M, Output: $10/1M)

- Her plan: ~50,000 token input + ~15,000 token output
- Maliyet per plan: ~$0.27

### Exa API (Free: 1000 search/ay)

- Her plan: ~20 arama
- 50 plan/ay ücretsiz

## 🎯 Sonraki Adımlar

1. ✅ Kendi seyahat planınızı oluşturun
2. ✅ Farklı destinasyonları deneyin
3. ✅ Bütçe seviyelerini karşılaştırın
4. ✅ Oluşturulan planları inceleyin
5. ✅ GitHub'a push edin (`.env` hariç!)

## 🚀 Gelişmiş Kullanım

### Toplu Plan Oluşturma

```python
# batch_create.py
from base.models import TravelRequest
from base.agents import generate_travel_plan

destinations = [
    "Tokyo, Japan",
    "Paris, France",
    "New York, USA",
    "Barcelona, Spain"
]

for dest in destinations:
    request = TravelRequest(
        destination=dest,
        start_date="2025-08-01",
        end_date="2025-08-08",
        budget_level="mid-range",
        travelers_count=2,
        interests=["culture", "food"]
    )
    
    plan, content = generate_travel_plan(request)
    print(f"✅ {dest} planı oluşturuldu!")
```

## 📚 Ek Kaynaklar

- OpenAI Docs: https://platform.openai.com/docs
- Exa API Docs: https://docs.exa.ai/
- Pydantic Docs: https://docs.pydantic.dev/
- Python dotenv: https://pypi.org/project/python-dotenv/

## ✨ İpuçları

1. **API Limitlerini Yönetin**: Free tier'da dikkatli kullanın
2. **Planları Sakın**: Oluşturulan planlar değerli, yedekleyin
3. **Farklı Bütçeleri Deneyin**: Budget vs Luxury karşılaştırın
4. **Özel İstekler Ekleyin**: Ne kadar detay o kadar iyi plan
5. **Sonuçları Paylaşın**: İyi planları arkadaşlarınızla paylaşın

## 🎉 Tebrikler!

Artık kendi AI-powered seyahat planlama asistanınız var! 

**İyi seyahatler! 🌍✈️**

---

**Sorularınız mı var?** GitHub'da issue açın!
**Beğendiniz mi?** ⭐ Yıldız vermeyi unutmayın!