from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List, Optional

@dataclass
class Card:
    id: int
    question: str
    answer: str
    reviewed_on: Optional[datetime] = None
    interval: int = 1
    repetitions: int = 1

@dataclass
class Deck:
    id: int
    name: str
    cards: List[Card]
    schedule: List[int] = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
