import pytest
from src.card import CardManager

@pytest.fixture
def card_manager(sample_card):
    return CardManager(sample_card)

def test_review(card_manager):
    # Initial review
    assert card_manager.review('Answer')
    # Subsequent review
    assert card_manager.review('Answer')