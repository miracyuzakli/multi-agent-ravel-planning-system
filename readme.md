# 🌍 Akıllı Seyahat Planlama Asistanı

5 uzman AI agentının koordineli çalışmasıyla oluşturulan kapsamlı seyahat planları. Her agent farklı bir uzmanlık alanında çalışarak sizin için kişiselleştirilmiş, detaylı ve güvenilir seyahat planları hazırlar.

## ✨ Özellikler

### 🤖 5 Uzman AI Agent

1. **🔬 Destination Research Agent** - Destinasyon Araştırmacısı
   - Güncel destinasyon bilgileri
   - İklim ve hava durumu analizi
   - Vize gereksinimleri
   - Turistik yerler ve gizli mekanlar

2. **💰 Budget Optimizer Agent** - Bütçe Uzmanı
   - Detaylı maliyet analizi
   - Uçuş ve konaklama karşılaştırması
   - Günlük harcama tahminleri
   - Tasarruf önerileri

3. **📅 Itinerary Creator Agent** - Program Planlayıcısı
   - Gün gün detaylı program
   - Coğrafi optimizasyon
   - Restoran ve aktivite önerileri
   - Alternatif planlar

4. **🎭 Cultural Advisor Agent** - Kültür Danışmanı
   - Yerel görgü kuralları
   - Temel dil rehberi (20+ ifade)
   - Kıyafet ve davranış tavsiyeleri
   - Yerel gelenekler

5. **⚕️ Safety Advisor Agent** - Güvenlik Uzmanı
   - Güvenlik durumu analizi
   - Sağlık önlemleri
   - Acil durum bilgileri
   - Dolandırıcılık uyarıları

### 🎯 Ek Özellikler

- ✅ Web araştırması ile güncel bilgiler
- ✅ Kişiselleştirilmiş öneriler
- ✅ Markdown formatında çıktı
- ✅ Bavul hazırlama listesi
- ✅ Rezervasyon kontrol listesi
- ✅ Türkçe dil desteği

## 📋 Gereksinimler

- Python 3.8+
- OpenAI API anahtarı (GPT-4o)
- Exa API anahtarı (Web araması)
- Firecrawl API anahtarı (Opsiyonel - Web scraping)

## 🚀 Kurulum

### 1. Repository'yi klonlayın

```bash
git clone <repository-url>
cd travel-planner-assistant
```

### 2. Virtual environment oluşturun

```bash
# Windows
python -m venv env
env\Scripts\activate

# Linux/Mac
python3 -m venv env
source env/bin/activate
```

### 3. Bağımlılıkları kurun

```bash
pip install -r requirements.txt
```

### 4. API anahtarlarını ayarlayın

```bash
# .env.example dosyasını kopyalayın
cp .env.example .env

# .env dosyasını düzenleyin ve API anahtarlarınızı ekleyin
```

`.env` dosyası içeriği:
```env
OPENAI_API_KEY=your_openai_api_key_here
EXA_API_KEY=your_exa_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here  # Opsiyonel
```

### 5. Çalıştırın

```bash
python main.py
```

## 📖 Kullanım

### İnteraktif Mod

Program çalıştırıldığında size seyahat bilgilerinizi sorar:

```
📍 Destinasyon: Tokyo, Japan
📅 Başlangıç tarihi: 2025-06-15
   Bitiş tarihi: 2025-06-22
👥 Kaç kişi: 2
💰 Bütçe seviyesi: 2 (Mid-range)
🎯 İlgi alanları: culture, food, technology
📝 Özel istekler: Modern ve geleneksel deneyim karışımı
```

### Örnek Kullanım

Hızlı test için örnek seyahat planı oluşturabilirsiniz:

```bash
python main.py
# "2. Örnek seyahat planı oluştur" seçeneğini seçin
```

## 📁 Proje Yapısı

```
travel-planner-assistant/
├── main.py                 # Ana çalıştırma dosyası
├── requirements.txt        # Python bağımlılıkları
├── .env                    # API anahtarları (GİZLİ)
├── .env.example           # API anahtarları örnek
├── README.md              # Bu dosya
├── base/                  # Core modüller
│   ├── __init__.py
│   ├── agents.py          # AI agentlar
│   ├── models.py          # Veri modelleri
│   └── prompts.py         # AI prompt'ları
├── utils/                 # Yardımcı fonksiyonlar
│   ├── __init__.py
│   └── helpers.py
└── travel_plans/          # Oluşturulan planlar
    └── *.md              # Markdown dosyaları
```

## 🎨 Çıktı Formatı

Oluşturulan seyahat planları şunları içerir:

```markdown
# Tokyo Seyahat Planı

## 📋 İçindekiler
1. Destinasyon Bilgileri
2. Bütçe Analizi
3. Günlük Program (7 gün)
4. Kültürel Rehber
5. Güvenlik ve Sağlık
6. Bavul Listesi
7. Rezervasyon Kontrol Listesi

## 🌍 Destinasyon Bilgileri
- İklim ve hava durumu
- Vize gereksinimleri
- Mutlaka görülmesi gerekenler
- Gizli mekanlar
...
```

## ⚙️ Yapılandırma

### Model Ayarları

`.env` dosyasında model ayarlarını değiştirebilirsiniz:

```env
MODEL_NAME=gpt-4o
TEMPERATURE=0.7
```

### Dil Ayarı

```env
LANGUAGE=tr  # Türkçe çıktı için
```

## 🔧 Sorun Giderme

### API Anahtarı Hatası

```
❌ Eksik API anahtarları:
   - OPENAI_API_KEY
```

**Çözüm**: `.env` dosyasını oluşturun ve API anahtarlarınızı ekleyin.

### Bağımlılık Hatası

```bash
pip install -r requirements.txt --upgrade
```

### Web Araması Hatası

Eğer Exa API çalışmıyorsa:
1. API anahtarınızı kontrol edin
2. İnternet bağlantınızı kontrol edin
3. API limitinizi kontrol edin

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🙏 Teşekkürler

Bu proje [multi-agent-article-generator](https://github.com/miracyuzakli/multi-agent-article-generator) projesinden ilham alınarak geliştirilmiştir.

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

## 🔮 Gelecek Özellikler

- [ ] Görsel önerileri (Unsplash entegrasyonu)
- [ ] Otel fiyat karşılaştırması API'si
- [ ] Uçuş fiyat takibi
- [ ] Sosyal medya paylaşım formatları
- [ ] PDF export
- [ ] Multi-dil desteği (İngilizce, vb.)
- [ ] Interaktif harita entegrasyonu
- [ ] Hava durumu API entegrasyonu

## ⚠️ Önemli Notlar

- Bu sistem AI tarafından oluşturulmuştur
- Seyahat öncesi tüm bilgileri resmi kaynaklardan doğrulayın
- Fiyatlar tahminidir, güncel fiyatları kontrol edin
- Vize gereksinimleri değişebilir
- Güvenlik durumunu resmi kaynaklardan kontrol edin

## 📊 Örnek Çıktılar

Oluşturulan planlar `travel_plans/` klasöründe saklanır:

- `Tokyo_Japan_20250105_143022.md`
- `Paris_France_20250106_091534.md`
- `Istanbul_Turkey_20250107_162145.md`

Her plan yaklaşık **5000-8000 kelime** uzunluğunda ve **detaylı bilgiler** içerir.

---

**⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!**

**🎉 İyi seyahatler!**