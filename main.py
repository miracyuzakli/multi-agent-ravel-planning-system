"""
Akıllı Seyahat Planlama Asistanı
=================================
Ana çalıştırma dosyası

Kullanım:
    python main.py
"""

import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from dotenv import load_dotenv

# Base modüllerini import et
from base.models import TravelRequest
from base.agents import generate_travel_plan


def load_environment():
    """Çevre değişkenlerini yükler"""
    load_dotenv()
    
    required_keys = ["OPENAI_API_KEY", "EXA_API_KEY"]
    missing_keys = [key for key in required_keys if not os.getenv(key)]
    
    if missing_keys:
        print("❌ Eksik API anahtarları:")
        for key in missing_keys:
            print(f"   - {key}")
        print("\n💡 Lütfen .env dosyasını oluşturun ve API anahtarlarınızı ekleyin.")
        print("   Örnek: .env.example dosyasını kopyalayıp .env olarak kaydedin.")
        sys.exit(1)
    
    print("✅ API anahtarları yüklendi")


def save_travel_plan(plan_content: str, destination: str):
    """Seyahat planını dosyaya kaydeder"""
    output_dir = Path("travel_plans")
    output_dir.mkdir(exist_ok=True)
    
    # Dosya adı: destination_tarih.md
    safe_destination = "".join(c for c in destination if c.isalnum() or c in (' ', '-', '_')).strip()
    safe_destination = safe_destination.replace(' ', '_')
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_destination}_{timestamp}.md"
    
    filepath = output_dir / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(plan_content)
    
    print(f"\n💾 Plan kaydedildi: {filepath}")
    return filepath


def get_user_input():
    """Kullanıcıdan seyahat bilgilerini alır"""
    print("\n" + "=" * 80)
    print("🌍 AKILLI SEYAHAT PLANLAMA ASİSTANI")
    print("=" * 80)
    print("\nLütfen seyahat bilgilerinizi girin:\n")
    
    # Destinasyon
    destination = input("📍 Destinasyon (şehir, ülke): ").strip()
    if not destination:
        print("❌ Destinasyon boş olamaz!")
        sys.exit(1)
    
    # Tarihler
    print("\n📅 Tarih bilgileri (YYYY-MM-DD formatında):")
    start_date_str = input("   Başlangıç tarihi: ").strip()
    end_date_str = input("   Bitiş tarihi: ").strip()
    
    try:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
        
        if end_date <= start_date:
            print("❌ Bitiş tarihi başlangıç tarihinden sonra olmalı!")
            sys.exit(1)
    except ValueError:
        print("❌ Geçersiz tarih formatı! YYYY-MM-DD formatında girin (örn: 2025-06-15)")
        sys.exit(1)
    
    # Kişi sayısı
    travelers_count = input("\n👥 Kaç kişi seyahat edecek? (varsayılan: 1): ").strip()
    travelers_count = int(travelers_count) if travelers_count else 1
    
    # Bütçe seviyesi
    print("\n💰 Bütçe seviyesi:")
    print("   1. Budget (Ekonomik)")
    print("   2. Mid-range (Orta)")
    print("   3. Luxury (Lüks)")
    budget_choice = input("   Seçiminiz (1-3, varsayılan: 2): ").strip()
    
    budget_map = {
        "1": "budget",
        "2": "mid-range",
        "3": "luxury",
        "": "mid-range"
    }
    budget_level = budget_map.get(budget_choice, "mid-range")
    
    # İlgi alanları
    print("\n🎯 İlgi alanları (virgülle ayırın):")
    print("   Örnekler: history, nature, food, culture, adventure, shopping, nightlife")
    interests_input = input("   İlgi alanları: ").strip()
    interests = [i.strip() for i in interests_input.split(",")] if interests_input else []
    
    # Özel istekler
    print("\n📝 Özel istekler veya kısıtlamalar (isteğe bağlı):")
    special_requirements = input("   (Örn: Çocuklu aile, engelli erişimi, vejetaryen): ").strip()
    
    return TravelRequest(
        destination=destination,
        start_date=start_date_str,
        end_date=end_date_str,
        budget_level=budget_level,
        travelers_count=travelers_count,
        interests=interests,
        special_requirements=special_requirements if special_requirements else None
    )


def use_example_request():
    """Örnek seyahat talebi kullanır"""
    print("\n" + "=" * 80)
    print("🌍 ÖRNEK SEYAHAT PLANI OLUŞTURULUYOR")
    print("=" * 80)
    
    # Örnek 1: Tokyo Seyahati
    return TravelRequest(
        destination="Tokyo, Japan",
        start_date=(datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d"),
        end_date=(datetime.now() + timedelta(days=67)).strftime("%Y-%m-%d"),
        budget_level="mid-range",
        travelers_count=2,
        interests=["culture", "food", "technology", "history"],
        special_requirements="Modern ve geleneksel deneyimlerin karışımı istiyoruz"
    )


def display_summary(travel_request: TravelRequest):
    """Seyahat talebinin özetini gösterir"""
    print("\n" + "=" * 80)
    print("📋 SEYAHAT PLANI ÖZETİ")
    print("=" * 80)
    print(f"📍 Destinasyon: {travel_request.destination}")
    print(f"📅 Tarih: {travel_request.start_date} → {travel_request.end_date}")
    print(f"👥 Kişi Sayısı: {travel_request.travelers_count}")
    print(f"💰 Bütçe: {travel_request.budget_level.upper()}")
    print(f"🎯 İlgi Alanları: {', '.join(travel_request.interests) if travel_request.interests else 'Genel'}")
    if travel_request.special_requirements:
        print(f"📝 Özel İstekler: {travel_request.special_requirements}")
    print("=" * 80)


def main():
    """Ana fonksiyon"""
    print("\n🚀 Akıllı Seyahat Planlama Asistanı Başlatılıyor...\n")
    
    # Çevre değişkenlerini yükle
    load_environment()
    
    # Kullanıcı girişi al
    print("\nNasıl devam etmek istersiniz?")
    print("1. Kendi seyahat bilgilerimi gireceğim")
    print("2. Örnek seyahat planı oluştur (hızlı test)")
    
    choice = input("\nSeçiminiz (1-2, varsayılan: 1): ").strip()
    
    if choice == "2":
        travel_request = use_example_request()
    else:
        travel_request = get_user_input()
    
    # Özeti göster ve onay al
    display_summary(travel_request)
    
    confirm = input("\n✅ Devam edilsin mi? (E/h, varsayılan: E): ").strip().lower()
    if confirm in ['h', 'n', 'no', 'hayır']:
        print("❌ İşlem iptal edildi.")
        sys.exit(0)
    
    # Seyahat planını oluştur
    try:
        plan, final_content = generate_travel_plan(travel_request)
        
        # Planı kaydet
        filepath = save_travel_plan(final_content, travel_request.destination)
        
        # Başarı mesajı
        print("\n" + "=" * 80)
        print("✨ SEYAHATİNİZ İÇİN KAPSAMLI BİR PLAN OLUŞTURULDU!")
        print("=" * 80)
        print(f"\n📁 Dosya konumu: {filepath}")
        print(f"📄 Dosya boyutu: {filepath.stat().st_size / 1024:.2f} KB")
        
        # Planın kısa önizlemesini göster
        print("\n📖 Plan Önizlemesi:")
        print("-" * 80)
        lines = final_content.split("\n")
        print("\n".join(lines[:30]))
        if len(lines) > 30:
            print("\n... (devamı dosyada)")
        print("-" * 80)
        
        print("\n💡 İpucu: Dosyayı bir Markdown görüntüleyici ile açabilirsiniz.")
        print("   Örneğin: Visual Studio Code, Typora, veya online Markdown editörleri")
        
        print("\n🎉 İyi seyahatler!")
        
    except Exception as e:
        print("\n" + "=" * 80)
        print("❌ HATA OLUŞTU!")
        print("=" * 80)
        print(f"Hata detayı: {str(e)}")
        print("\n💡 Lütfen API anahtarlarınızı ve internet bağlantınızı kontrol edin.")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ İşlem kullanıcı tarafından iptal edildi.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {str(e)}")
        sys.exit(1)