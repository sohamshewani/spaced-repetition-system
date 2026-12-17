import pytest
from src.forgetting_curve import ForgettingCurve
from src.data_models import Card

@pytest.fixture
def forgetting_curve(sample_card):
    return ForgettingCurve(sample_card)

def test_calculate_next_review(forgetting_curve):
    next_review = forgetting_curve.calculate_next_review()
    assert isinstance(next_review, datetime)
