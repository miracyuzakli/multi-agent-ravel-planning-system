"""
Pydantic Veri Modelleri
========================
Agent'lar arası veri aktarımı için kullanılacak modeller.
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime


class TravelRequest(BaseModel):
    """Kullanıcının seyahat talebi"""
    destination: str = Field(..., description="Hedef destinasyon (şehir, ülke)")
    start_date: str = Field(..., description="Başlangıç tarihi (YYYY-MM-DD)")
    end_date: str = Field(..., description="Bitiş tarihi (YYYY-MM-DD)")
    budget_level: str = Field(..., description="Bütçe seviyesi: budget, mid-range, luxury")
    travelers_count: int = Field(default=1, description="Seyahat eden kişi sayısı")
    interests: List[str] = Field(default_factory=list, description="İlgi alanları: history, nature, food, culture, adventure")
    special_requirements: Optional[str] = Field(None, description="Özel istekler veya kısıtlamalar")


class DestinationInfo(BaseModel):
    """Destinasyon araştırma sonuçları"""
    destination: str
    climate_info: str
    best_visit_time: str
    visa_requirements: str
    safety_info: str
    must_see_places: List[Dict[str, str]]
    hidden_gems: List[str]
    local_transportation: Dict[str, str]
    local_cuisine: List[str]
    special_notes: List[str]
    sources: List[str] = Field(default_factory=list)


class BudgetBreakdown(BaseModel):
    """Bütçe detayları"""
    total_estimated_cost: float
    currency: str
    transportation_cost: Dict[str, float]
    accommodation_cost: Dict[str, float]
    food_daily_cost: float
    activities_cost: float
    shopping_budget: float
    savings_tips: List[str]
    currency_info: Dict[str, str]
    accommodation_suggestions: List[Dict[str, str]]


class DailyItinerary(BaseModel):
    """Günlük program"""
    day_number: int
    date: str
    theme: str
    morning_activities: List[Dict[str, str]]
    lunch_suggestion: Dict[str, str]
    afternoon_activities: List[Dict[str, str]]
    dinner_suggestion: Dict[str, str]
    evening_activities: List[Dict[str, str]]
    alternative_plan: List[str]
    daily_notes: List[str]


class CulturalGuide(BaseModel):
    """Kültürel rehber bilgileri"""
    etiquette_rules: List[str]
    cultural_sensitivities: List[str]
    basic_phrases: Dict[str, str]
    dress_code: List[str]
    tipping_culture: str
    local_customs: List[str]
    dos_and_donts: Dict[str, List[str]]


class SafetyInfo(BaseModel):
    """Güvenlik ve sağlık bilgileri"""
    safety_score: str
    emergency_contacts: Dict[str, str]
    health_precautions: List[str]
    vaccination_requirements: List[str]
    travel_insurance: str
    common_scams: List[str]
    safe_areas: List[str]
    areas_to_avoid: List[str]


class CompleteTravelPlan(BaseModel):
    """Tüm bilgileri içeren tam seyahat planı"""
    travel_request: TravelRequest
    destination_info: DestinationInfo
    budget_breakdown: BudgetBreakdown
    daily_itineraries: List[DailyItinerary]
    cultural_guide: CulturalGuide
    safety_info: SafetyInfo
    generated_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    plan_summary: str
    packing_list: List[str] = Field(default_factory=list)
    booking_checklist: List[str] = Field(default_factory=list)


class AgentResponse(BaseModel):
    """Agent'tan gelen yanıt"""
    agent_name: str
    status: str  # "success", "error", "partial"
    data: Optional[Dict] = None
    error_message: Optional[str] = None
    execution_time: Optional[float] = None