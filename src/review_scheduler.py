from src.data_models import Deck
from src.card import CardManager

from datetime import datetime, timedelta
from typing import List


class ReviewScheduler:
    def __init__(self, deck: Deck):
        self.deck = deck
        self.review_cards = self.deck.review_cards

    def schedule_reviews(self) -> List[CardManager]:
        return self.review_cards()
