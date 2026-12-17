from src.data_models import Deck, Card
from src.card import CardManager
from src.deck import DeckManager
from src.review_scheduler import ReviewScheduler
from src.forgetting_curve import ForgettingCurve

from typing import List, Optional

class SessionManager:
    def __init__(self):
        self.decks = []
        self.current_deck_id = None

    def load_decks(self, decks: List[Deck]):
        self.decks = decks

    def select_deck(self, deck_id: int) -> Optional[DeckManager]:
        deck = next((deck for deck in self.decks if deck.id == deck_id), None)
        if deck:
            self.current_deck_id = deck_id
            return DeckManager(deck)
        else:
            return None

    def review_cards(self) -> Optional[List[CardManager]]:
        if self.current_deck_id is not None:
            deck_manager = self.select_deck(self.current_deck_id)
            if deck_manager:
                return deck_manager.review_cards()
        return None
