"""
AI Agentlar ve Fonksiyonlar
============================
Seyahat planı oluşturmak için kullanılan tüm agentlar.
"""

import os
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from openai import OpenAI
from exa_py import Exa
import requests

from .models import (
    TravelRequest, DestinationInfo, BudgetBreakdown,
    DailyItinerary, CulturalGuide, SafetyInfo,
    CompleteTravelPlan, AgentResponse
)
from .prompts import (
    DESTINATION_RESEARCH_SYSTEM, DESTINATION_RESEARCH_PROMPT,
    BUDGET_OPTIMIZER_SYSTEM, BUDGET_OPTIMIZER_PROMPT,
    ITINERARY_CREATOR_SYSTEM, ITINERARY_CREATOR_PROMPT,
    CULTURAL_ADVISOR_SYSTEM, CULTURAL_ADVISOR_PROMPT,
    SAFETY_ADVISOR_SYSTEM, SAFETY_ADVISOR_PROMPT,
    ORCHESTRATOR_SYSTEM, FINAL_OUTPUT_TEMPLATE
)
from dotenv import load_dotenv

load_dotenv()
# =============================================================================
# API İstemcileri
# =============================================================================

class APIClients:
    """API istemcilerini yönetir"""
    
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.exa_client = Exa(api_key=os.getenv("EXA_API_KEY"))
        self.firecrawl_api_key = os.getenv("FIRECRAWL_API_KEY")
        self.model_name = os.getenv("MODEL_NAME", "gpt-4o")
        self.temperature = float(os.getenv("TEMPERATURE", "0.7"))
    
    def get_openai_client(self):
        return self.openai_client
    
    def get_exa_client(self):
        return self.exa_client
    
    def get_firecrawl_key(self):
        return self.firecrawl_api_key


# Global API clients
api_clients = APIClients()


# =============================================================================
# Yardımcı Fonksiyonlar
# =============================================================================

def calculate_days_between(start_date: str, end_date: str) -> int:
    """İki tarih arasındaki gün sayısını hesaplar"""
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    return (end - start).days + 1


def format_date_turkish(date_str: str) -> str:
    """Tarihi Türkçe formata çevirir"""
    months_tr = {
        1: "Ocak", 2: "Şubat", 3: "Mart", 4: "Nisan",
        5: "Mayıs", 6: "Haziran", 7: "Temmuz", 8: "Ağustos",
        9: "Eylül", 10: "Ekim", 11: "Kasım", 12: "Aralık"
    }
    date = datetime.strptime(date_str, "%Y-%m-%d")
    return f"{date.day} {months_tr[date.month]} {date.year}"


def web_search_exa(query: str, num_results: int = 10, days_back: int = 90) -> List[Dict]:
    """Exa API ile web araması yapar"""
    try:
        exa = api_clients.get_exa_client()
        start_date = (datetime.now() - timedelta(days=days_back)).strftime("%Y-%m-%d")
        
        results = exa.search_and_contents(
            query=query,
            type="neural",
            num_results=num_results,
            start_published_date=start_date,
            text=True
        )
        
        formatted_results = []
        for result in results.results:
            formatted_results.append({
                "title": result.title,
                "url": result.url,
                "text": result.text[:500] if result.text else "",
                "published_date": result.published_date if hasattr(result, 'published_date') else None
            })
        
        return formatted_results
    except Exception as e:
        print(f"❌ Exa arama hatası: {str(e)}")
        return []


def scrape_with_firecrawl(url: str) -> Optional[str]:
    """Firecrawl API ile web scraping yapar"""
    try:
        api_key = api_clients.get_firecrawl_key()
        if not api_key:
            return None
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "url": url,
            "formats": ["markdown"]
        }
        
        response = requests.post(
            "https://api.firecrawl.dev/v1/scrape",
            headers=headers,
            json=data
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("data", {}).get("markdown", "")
        else:
            return None
    except Exception as e:
        print(f"❌ Firecrawl scraping hatası: {str(e)}")
        return None


def call_openai_agent(system_prompt: str, user_prompt: str) -> str:
    """OpenAI API'yi çağırır"""
    try:
        client = api_clients.get_openai_client()
        
        response = client.chat.completions.create(
            model=api_clients.model_name,
            temperature=api_clients.temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"❌ OpenAI API hatası: {str(e)}")
        return ""


# =============================================================================
# AGENT 1: Destination Research Agent
# =============================================================================

def destination_research_agent(travel_request: TravelRequest) -> AgentResponse:
    """Destinasyon araştırması yapar"""
    print("\n🔬 Destination Research Agent çalışıyor...")
    start_time = time.time()
    
    try:
        # Web araması yap
        search_queries = [
            f"{travel_request.destination} travel guide {datetime.now().year}",
            f"{travel_request.destination} tourist attractions",
            f"{travel_request.destination} hidden gems",
            f"{travel_request.destination} local transportation",
            f"{travel_request.destination} best time to visit"
        ]
        
        all_results = []
        for query in search_queries:
            print(f"  🔍 Arıyor: {query}")
            results = web_search_exa(query, num_results=3)
            all_results.extend(results)
        
        # Araştırma verilerini birleştir
        research_context = "\n\n".join([
            f"**{r['title']}**\n{r['text']}\nKaynak: {r['url']}"
            for r in all_results[:15]
        ])
        
        # Eğer yeterli bilgi yoksa scraping yap
        if len(all_results) < 3:
            print("  ⚠️ Yeterli kaynak bulunamadı, scraping yapılıyor...")
            for result in all_results[:2]:
                scraped = scrape_with_firecrawl(result['url'])
                if scraped:
                    research_context += f"\n\n{scraped[:1000]}"
        
        # Prompt'u hazırla
        days = calculate_days_between(travel_request.start_date, travel_request.end_date)
        
        user_prompt = DESTINATION_RESEARCH_PROMPT.format(
            destination=travel_request.destination,
            start_date=format_date_turkish(travel_request.start_date),
            end_date=format_date_turkish(travel_request.end_date),
            travelers_count=travel_request.travelers_count,
            interests=", ".join(travel_request.interests) if travel_request.interests else "Genel",
            special_requirements=travel_request.special_requirements or "Yok"
        )
        
        user_prompt += f"\n\nAraştırma Verileri:\n{research_context}"
        
        # AI'dan yanıt al
        response_text = call_openai_agent(DESTINATION_RESEARCH_SYSTEM, user_prompt)
        
        execution_time = time.time() - start_time
        print(f"  ✅ Tamamlandı ({execution_time:.2f}s)")
        
        return AgentResponse(
            agent_name="Destination Research Agent",
            status="success",
            data={"content": response_text, "sources": [r['url'] for r in all_results[:10]]},
            execution_time=execution_time
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"  ❌ Hata: {str(e)}")
        return AgentResponse(
            agent_name="Destination Research Agent",
            status="error",
            error_message=str(e),
            execution_time=execution_time
        )


# =============================================================================
# AGENT 2: Budget Optimizer Agent
# =============================================================================

def budget_optimizer_agent(travel_request: TravelRequest, destination_info: str) -> AgentResponse:
    """Bütçe optimizasyonu yapar"""
    print("\n💰 Budget Optimizer Agent çalışıyor...")
    start_time = time.time()
    
    try:
        # Bütçe ile ilgili web araması
        search_queries = [
            f"{travel_request.destination} flight prices from Istanbul",
            f"{travel_request.destination} hotel prices {travel_request.budget_level}",
            f"{travel_request.destination} cost of living",
            f"{travel_request.destination} average daily expenses"
        ]
        
        all_results = []
        for query in search_queries:
            print(f"  🔍 Arıyor: {query}")
            results = web_search_exa(query, num_results=3)
            all_results.extend(results)
        
        # Araştırma verilerini birleştir
        budget_context = "\n\n".join([
            f"**{r['title']}**\n{r['text']}\nKaynak: {r['url']}"
            for r in all_results[:12]
        ])
        
        # Prompt'u hazırla
        days = calculate_days_between(travel_request.start_date, travel_request.end_date)
        nights = days - 1
        
        user_prompt = BUDGET_OPTIMIZER_PROMPT.format(
            destination=travel_request.destination,
            start_date=format_date_turkish(travel_request.start_date),
            end_date=format_date_turkish(travel_request.end_date),
            days=days,
            nights=nights,
            travelers_count=travel_request.travelers_count,
            budget_level=travel_request.budget_level
        )
        
        user_prompt += f"\n\nDestinasyon Bilgileri:\n{destination_info[:1000]}"
        user_prompt += f"\n\nFiyat Araştırması:\n{budget_context}"
        
        # AI'dan yanıt al
        response_text = call_openai_agent(BUDGET_OPTIMIZER_SYSTEM, user_prompt)
        
        execution_time = time.time() - start_time
        print(f"  ✅ Tamamlandı ({execution_time:.2f}s)")
        
        return AgentResponse(
            agent_name="Budget Optimizer Agent",
            status="success",
            data={"content": response_text},
            execution_time=execution_time
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"  ❌ Hata: {str(e)}")
        return AgentResponse(
            agent_name="Budget Optimizer Agent",
            status="error",
            error_message=str(e),
            execution_time=execution_time
        )


# =============================================================================
# AGENT 3: Itinerary Creator Agent
# =============================================================================

def itinerary_creator_agent(
    travel_request: TravelRequest, 
    destination_info: str,
    budget_info: str
) -> AgentResponse:
    """Günlük seyahat programı oluşturur"""
    print("\n📅 Itinerary Creator Agent çalışıyor...")
    start_time = time.time()
    
    try:
        days = calculate_days_between(travel_request.start_date, travel_request.end_date)
        
        user_prompt = ITINERARY_CREATOR_PROMPT.format(
            destination=travel_request.destination,
            days=days,
            destination_info=destination_info[:2000],
            interests=", ".join(travel_request.interests) if travel_request.interests else "Genel",
            travelers_count=travel_request.travelers_count,
            budget_level=travel_request.budget_level,
            special_requirements=travel_request.special_requirements or "Yok"
        )
        
        user_prompt += f"\n\nBütçe Bilgileri:\n{budget_info[:1000]}"
        
        # AI'dan yanıt al
        response_text = call_openai_agent(ITINERARY_CREATOR_SYSTEM, user_prompt)
        
        execution_time = time.time() - start_time
        print(f"  ✅ Tamamlandı ({execution_time:.2f}s)")
        
        return AgentResponse(
            agent_name="Itinerary Creator Agent",
            status="success",
            data={"content": response_text},
            execution_time=execution_time
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"  ❌ Hata: {str(e)}")
        return AgentResponse(
            agent_name="Itinerary Creator Agent",
            status="error",
            error_message=str(e),
            execution_time=execution_time
        )


# =============================================================================
# AGENT 4: Cultural Advisor Agent
# =============================================================================

def cultural_advisor_agent(travel_request: TravelRequest) -> AgentResponse:
    """Kültürel rehber hazırlar"""
    print("\n🎭 Cultural Advisor Agent çalışıyor...")
    start_time = time.time()
    
    try:
        # Kültür ile ilgili web araması
        search_queries = [
            f"{travel_request.destination} culture and etiquette",
            f"{travel_request.destination} local customs traditions",
            f"{travel_request.destination} basic phrases language"
        ]
        
        all_results = []
        for query in search_queries:
            print(f"  🔍 Arıyor: {query}")
            results = web_search_exa(query, num_results=3)
            all_results.extend(results)
        
        # Araştırma verilerini birleştir
        culture_context = "\n\n".join([
            f"**{r['title']}**\n{r['text']}\nKaynak: {r['url']}"
            for r in all_results[:10]
        ])
        
        user_prompt = CULTURAL_ADVISOR_PROMPT.format(
            destination=travel_request.destination
        )
        
        user_prompt += f"\n\nKültürel Araştırma:\n{culture_context}"
        
        # AI'dan yanıt al
        response_text = call_openai_agent(CULTURAL_ADVISOR_SYSTEM, user_prompt)
        
        execution_time = time.time() - start_time
        print(f"  ✅ Tamamlandı ({execution_time:.2f}s)")
        
        return AgentResponse(
            agent_name="Cultural Advisor Agent",
            status="success",
            data={"content": response_text},
            execution_time=execution_time
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"  ❌ Hata: {str(e)}")
        return AgentResponse(
            agent_name="Cultural Advisor Agent",
            status="error",
            error_message=str(e),
            execution_time=execution_time
        )


# =============================================================================
# AGENT 5: Safety Advisor Agent
# =============================================================================

def safety_advisor_agent(travel_request: TravelRequest) -> AgentResponse:
    """Güvenlik ve sağlık rehberi hazırlar"""
    print("\n⚕️ Safety Advisor Agent çalışıyor...")
    start_time = time.time()
    
    try:
        # Güvenlik ile ilgili web araması
        search_queries = [
            f"{travel_request.destination} travel safety {datetime.now().year}",
            f"{travel_request.destination} health requirements vaccinations",
            f"{travel_request.destination} common scams tourists"
        ]
        
        all_results = []
        for query in search_queries:
            print(f"  🔍 Arıyor: {query}")
            results = web_search_exa(query, num_results=3)
            all_results.extend(results)
        
        # Araştırma verilerini birleştir
        safety_context = "\n\n".join([
            f"**{r['title']}**\n{r['text']}\nKaynak: {r['url']}"
            for r in all_results[:10]
        ])
        
        user_prompt = SAFETY_ADVISOR_PROMPT.format(
            destination=travel_request.destination,
            start_date=format_date_turkish(travel_request.start_date),
            end_date=format_date_turkish(travel_request.end_date)
        )
        
        user_prompt += f"\n\nGüvenlik Araştırması:\n{safety_context}"
        
        # AI'dan yanıt al
        response_text = call_openai_agent(SAFETY_ADVISOR_SYSTEM, user_prompt)
        
        execution_time = time.time() - start_time
        print(f"  ✅ Tamamlandı ({execution_time:.2f}s)")
        
        return AgentResponse(
            agent_name="Safety Advisor Agent",
            status="success",
            data={"content": response_text},
            execution_time=execution_time
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"  ❌ Hata: {str(e)}")
        return AgentResponse(
            agent_name="Safety Advisor Agent",
            status="error",
            error_message=str(e),
            execution_time=execution_time
        )


# =============================================================================
# MASTER ORCHESTRATOR
# =============================================================================

def generate_travel_plan(travel_request: TravelRequest) -> CompleteTravelPlan:
    """Tüm agentları koordine ederek tam seyahat planı oluşturur"""
    print("=" * 80)
    print("🚀 Seyahat Planı Oluşturuluyor...")
    print("=" * 80)
    print(f"📍 Destinasyon: {travel_request.destination}")
    print(f"📅 Tarih: {travel_request.start_date} - {travel_request.end_date}")
    print(f"👥 Kişi Sayısı: {travel_request.travelers_count}")
    print(f"💰 Bütçe: {travel_request.budget_level}")
    print("=" * 80)
    
    total_start_time = time.time()
    
    # Agent 1: Destination Research
    dest_response = destination_research_agent(travel_request)
    destination_content = dest_response.data.get("content", "") if dest_response.data else ""
    
    # Agent 2: Budget Optimizer
    budget_response = budget_optimizer_agent(travel_request, destination_content)
    budget_content = budget_response.data.get("content", "") if budget_response.data else ""
    
    # Agent 3: Itinerary Creator
    itinerary_response = itinerary_creator_agent(travel_request, destination_content, budget_content)
    itinerary_content = itinerary_response.data.get("content", "") if itinerary_response.data else ""
    
    # Agent 4: Cultural Advisor
    culture_response = cultural_advisor_agent(travel_request)
    culture_content = culture_response.data.get("content", "") if culture_response.data else ""
    
    # Agent 5: Safety Advisor
    safety_response = safety_advisor_agent(travel_request)
    safety_content = safety_response.data.get("content", "") if safety_response.data else ""
    
    # Final planı oluştur
    print("\n📝 Final plan oluşturuluyor...")
    
    # Gün sayısını hesapla
    days = calculate_days_between(travel_request.start_date, travel_request.end_date)
    
    final_content = FINAL_OUTPUT_TEMPLATE.format(
        destination=travel_request.destination,
        start_date=format_date_turkish(travel_request.start_date),
        end_date=format_date_turkish(travel_request.end_date),
        days=days,
        travelers_count=travel_request.travelers_count,
        budget_level=travel_request.budget_level.upper(),
        destination_research=destination_content,
        budget_analysis=budget_content,
        itinerary=itinerary_content,
        cultural_guide=culture_content,
        safety_guide=safety_content,
        packing_list=generate_packing_list(travel_request),
        booking_checklist=generate_booking_checklist(travel_request),
        important_notes=generate_important_notes(travel_request),
        current_date=datetime.now().strftime("%d.%m.%Y %H:%M")
    )
    
    total_time = time.time() - total_start_time
    
    print("\n" + "=" * 80)
    print(f"✅ Seyahat planı başarıyla oluşturuldu! (Toplam süre: {total_time:.2f}s)")
    print("=" * 80)
    
    # CompleteTravelPlan objesi oluştur (basitleştirilmiş)
    plan = CompleteTravelPlan(
        travel_request=travel_request,
        destination_info=DestinationInfo(
            destination=travel_request.destination,
            climate_info="", best_visit_time="", visa_requirements="",
            safety_info="", must_see_places=[], hidden_gems=[],
            local_transportation={}, local_cuisine=[], special_notes=[]
        ),
        budget_breakdown=BudgetBreakdown(
            total_estimated_cost=0.0, currency="USD",
            transportation_cost={}, accommodation_cost={},
            food_daily_cost=0.0, activities_cost=0.0,
            shopping_budget=0.0, savings_tips=[],
            currency_info={}, accommodation_suggestions=[]
        ),
        daily_itineraries=[],
        cultural_guide=CulturalGuide(
            etiquette_rules=[], cultural_sensitivities=[],
            basic_phrases={}, dress_code=[], tipping_culture="",
            local_customs=[], dos_and_donts={"dos": [], "donts": []}
        ),
        safety_info=SafetyInfo(
            safety_score="", emergency_contacts={},
            health_precautions=[], vaccination_requirements=[],
            travel_insurance="", common_scams=[],
            safe_areas=[], areas_to_avoid=[]
        ),
        plan_summary=final_content
    )
    
    return plan, final_content


def generate_packing_list(travel_request: TravelRequest) -> str:
    """Bavul listesi oluşturur"""
    days = calculate_days_between(travel_request.start_date, travel_request.end_date)
    
    packing_list = f"""
### 👕 Kıyafetler
- [ ] Günlük kıyafetler ({days} güne yetecek kadar)
- [ ] Rahat yürüyüş ayakkabısı
- [ ] Şık kıyafet (akşam yemekleri için)
- [ ] İç çamaşırı ve çoraplar
- [ ] Pijama

### 🎒 Aksesuarlar
- [ ] Güneş gözlüğü
- [ ] Şapka/Kep
- [ ] Sırt çantası veya günlük çanta
- [ ] Şemsiye

### 📱 Elektronik
- [ ] Telefon ve şarj aleti
- [ ] Power bank
- [ ] Adaptör (ülkeye göre)
- [ ] Kulaklık

### 💊 Sağlık & Hijyen
- [ ] İlaçlar (varsa)
- [ ] Güneş kremi
- [ ] El dezenfektanı
- [ ] Maske
- [ ] Temel ilk yardım malzemeleri

### 📄 Evraklar
- [ ] Pasaport
- [ ] Vize (gerekiyorsa)
- [ ] Uçak biletleri (çıktı)
- [ ] Otel rezervasyonları
- [ ] Seyahat sigortası
- [ ] Kredi kartları
- [ ] Acil durum iletişim bilgileri

### 💰 Diğer
- [ ] Yerel para
- [ ] Seyahat rehberi/harita
- [ ] Su şişesi
- [ ] Fotoğraf makinesi (opsiyonel)
"""
    return packing_list


def generate_booking_checklist(travel_request: TravelRequest) -> str:
    """Rezervasyon kontrol listesi oluşturur"""
    checklist = f"""
### ✈️ Ulaşım
- [ ] Uçak bileti (gidiş-dönüş)
- [ ] Havalimanı transferi
- [ ] Yerel ulaşım kartı/bileti

### 🏨 Konaklama
- [ ] Otel rezervasyonu
- [ ] Otel onay maili alındı
- [ ] Check-in saati öğrenildi

### 🎫 Aktiviteler & Turlar
- [ ] Popüler müzeler için online bilet
- [ ] Turlar için rezervasyon
- [ ] Restoran rezervasyonları (gerekiyorsa)

### 📱 Dijital Hazırlık
- [ ] Google Maps offline harita indirildi
- [ ] Çeviri uygulaması yüklendi
- [ ] Seyahat planı telefona kaydedildi
- [ ] Önemli numaralar kaydedildi

### 💳 Mali Hazırlık
- [ ] Bankaya seyahat bildirimi yapıldı
- [ ] Döviz bozduruldu
- [ ] Acil durum için ekstra kart hazır

### ⚕️ Sağlık
- [ ] Seyahat sigortası alındı
- [ ] Gerekli aşılar yapıldı
- [ ] İlaç reçeteleri hazır
"""
    return checklist


def generate_important_notes(travel_request: TravelRequest) -> str:
    """Önemli notlar oluşturur"""
    notes = f"""
- ⏰ Uçak için en az 2-3 saat önce havalimanında olun
- 📱 Roaming paketinizi önceden aktif edin veya yerel SIM kart alın
- 💰 Küçük değerli banknotlar bulundurun (bahşiş için)
- 📸 Önemli evrakların fotoğrafını çekin ve cloud'a yükleyin
- 🗺️ İlk gün hafif bir program yapın (jet lag için)
- 🍽️ Yerel restoranları deneyin, turistik yerlerden uzak durun
- 🚨 Türk Konsolosluğu/Büyükelçiliği iletişim bilgilerini kaydedin
- 💊 Temel ilaçları yanınızda bulundurun
- 📞 Acil durum numaralarını ezberleyin
- 🔐 Değerli eşyalarınızı otel kasasında saklayın
"""
    return notes