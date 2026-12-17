import pytest
from src.deck import DeckManager

@pytest.fixture
def deck_manager(sample_deck):
    return DeckManager(sample_deck)

def test_review_cards(deck_manager):
    reviewed_cards = deck_manager.review_cards()
    assert len(reviewed_cards) > 0