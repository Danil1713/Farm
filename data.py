from models import Farmer, InsuranceProduct
from collections import deque

def init_farmers() -> dict:
    return {
        "1234567890": Farmer(
            name="Иван Петров",
            inn="1234567890",
            farm_area=120.5,
            history_yield=[28.5, 32.1, 30.4, 29.8]
        ),
        "9876543210": Farmer(
            name="Мария Смирнова",
            inn="9876543210",
            farm_area=85.0,
            history_yield=[18.2, 16.5, 19.0, 17.8]
        ),
        "5555555555": Farmer(
            name="Алексей Кузнецов",
            inn="5555555555",
            farm_area=200.0,
            history_yield=[12.5, 14.0, 11.8, 13.2]  # Низкая урожайность
        ),
        "1111111111": Farmer(
            name="Елена Васильева",
            inn="1111111111",
            farm_area=45.0,
            history_yield=[35.0, 38.5, 40.2, 37.8]  # Отличная урожайность
        ),
    }


def init_products() -> list:
    return [
        InsuranceProduct(1, "Защита от града", 1500.0, "Страхование от града и ливней"),
        InsuranceProduct(2, "Страхование урожая", 2000.0, "Полная защита урожая от всех рисков"),
        InsuranceProduct(3, "Экспресс-страховка", 1200.0, "Базовая защита на сезон"),
    ]


def init_application_queue() -> deque:
    return deque()