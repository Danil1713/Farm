from dataclasses import dataclass
from typing import List, Optional
from enum import Enum
import random


class ApplicationStatus(Enum):
    QUEUED = "В очереди"
    PROCESSING = "Обрабатывается"
    APPROVED = "Одобрена"
    REJECTED = "Отклонена"


class Person:

    def __init__(self, name: str, inn: str):
        self.name = name
        self.inn = inn

    def get_info(self) -> str:
        return f"{self.name} (ИНН: {self.inn})"


class Farmer(Person):
    def __init__(self, name: str, inn: str, farm_area: float, history_yield: List[float]):
        super().__init__(name, inn)
        self.farm_area = farm_area
        self.history_yield = history_yield

    def get_average_yield(self) -> float:
        if not self.history_yield:
            return 0.0
        return sum(self.history_yield) / len(self.history_yield)

    def get_risk_level(self) -> str:
        avg = self.get_average_yield()
        if avg >= 30:
            return "Низкий"
        elif avg >= 20:
            return "Средний"
        else:
            return "Высокий"

    def get_info(self) -> str:
        return f"{super().get_info()} | Площадь: {self.farm_area} га | Риск: {self.get_risk_level()}"


class InsuranceProduct:
    def __init__(self, product_id: int, name: str, rate_per_ha: float, description: str = ""):
        self.product_id = product_id
        self.name = name
        self.rate_per_ha = rate_per_ha
        self.description = description

    def calculate_price(self, area: float) -> float:
        return round(self.rate_per_ha * area, 2)


class Application:
    def __init__(self, app_id: int, farmer: Farmer, product: InsuranceProduct):
        self.app_id = app_id
        self.farmer = farmer
        self.product = product
        self.status = ApplicationStatus.QUEUED
        self.final_price = 0.0
        self.is_approved = False
        self.rejection_reason = ""

    def process(self) -> bool:
        self.status = ApplicationStatus.PROCESSING

        avg_yield = self.farmer.get_average_yield()
        if avg_yield < 15:
            self.status = ApplicationStatus.REJECTED
            self.rejection_reason = f"Слишком низкая урожайность ({avg_yield:.1f} ц/га)"
            self.is_approved = False
            return False

        if random.random() < 0.15:
            self.status = ApplicationStatus.REJECTED
            self.rejection_reason = "Прогнозируется высокий риск града"
            self.is_approved = False
            return False

        self.final_price = self.product.calculate_price(self.farmer.farm_area)
        self.status = ApplicationStatus.APPROVED
        self.is_approved = True
        return True

    def get_summary(self) -> str:
        if self.is_approved:
            return f"✅ Заявка #{self.app_id}: ОДОБРЕНА | {self.farmer.name} | {self.final_price} руб."
        else:
            return f"❌ Заявка #{self.app_id}: ОТКЛОНЕНА | {self.farmer.name} | Причина: {self.rejection_reason}"