import pytest
from src.session_manager import SessionManager
from src.data_models import Deck, Card

@pytest.fixture
def sample_deck() -> Deck:
    return Deck(
        id=1,
        name='Test Deck',
        cards=[Card(id=1, question='Question 1', answer='Answer 1')]
    )

@pytest.fixture
def session_manager(sample_deck) -> SessionManager:
    session = SessionManager()
    session.load_decks([sample_deck])
    return session

def test_select_deck(session_manager, sample_deck):
    deck_manager = session_manager.select_deck(sample_deck.id)
    assert deck_manager is not None

def test_review_cards(session_manager, sample_deck):
    deck_manager = session_manager.select_deck(sample_deck.id)
    reviewed_cards = deck_manager.review_cards()
    assert len(reviewed_cards) > 0