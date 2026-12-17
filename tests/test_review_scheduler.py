import pytest
from src.review_scheduler import ReviewScheduler
from src.data_models import Deck, Card

@pytest.fixture
def sample_deck_with_cards() -> Deck:
    return Deck(
        id=1,
        name='Test Deck',
        cards=[Card(id=1, question='Question 1', answer='Answer 1')]
    )

@pytest.fixture
def review_scheduler(sample_deck_with_cards) -> ReviewScheduler:
    return ReviewScheduler(sample_deck_with_cards)

def test_schedule_reviews(review_scheduler):
    reviewed_cards = review_scheduler.schedule_reviews()
    assert len(reviewed_cards) > 0