from src.data_models import Deck, Card
from src.card import CardManager

from typing import List, Optional


class DeckManager:
    def __init__(self, deck: Deck):
        self.deck = deck
        self.card_managers = [CardManager(card) for card in deck.cards]

    def review_cards(self) -> List[CardManager]:
        reviewed_cards = []
        for manager in self.card_managers:
            if manager.review(input(f'Answer: ').strip()):
                reviewed_cards.append(manager)
        return reviewed_cards
