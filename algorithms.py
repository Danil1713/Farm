from models import Application, Farmer, ApplicationStatus
from typing import List, Dict, Optional
from collections import deque


def find_farmer_by_inn(inn: str, farmers_db: Dict[str, Farmer]) -> Optional[Farmer]:
    return farmers_db.get(inn)


def sort_applications_by_risk(applications: List[Application]) -> List[Application]:
    return sorted(applications, key=lambda app: app.farmer.get_average_yield(), reverse=False)


def process_day_queue(queue: deque, max_process: int = 3) -> List[Application]:
    processed = []
    count = 0

    while queue and count < max_process:
        application = queue.popleft()
        application.process()
        processed.append(application)
        count += 1

    return processed


def get_high_risk_farmers(farmers_db: Dict[str, Farmer]) -> List[Farmer]:
    result = []
    for farmer in farmers_db.values():
        if farmer.get_risk_level() == "Высокий":
            result.append(farmer)
    return sorted(result, key=lambda f: f.get_average_yield())