from src.data_models import Card
from datetime import datetime, timedelta
from typing import Optional


class ForgettingCurve:
    def __init__(self, card: Card):
        self.card = card

    def calculate_next_review(self) -> Optional[datetime]:
        if self.card.reviewed_on is None:
            return None
        else:
            now = datetime.now()
            return now + timedelta(days=self.card.interval)
