from src.data_models import Card

class CardManager:
    def __init__(self, card: Card):
        self.card = card

    def review(self, answer: str) -> bool:
        if self.card.reviewed_on is None:
            self.card.reviewed_on = datetime.now()
            self.card.interval = self.card.schedule[0]
            self.card.repetitions += 1
            return True
        else:
            now = datetime.now()
            if now - self.card.reviewed_on >= timedelta(days=self.card.interval):
                self.card.reviewed_on = now
                self.card.interval = self.card.schedule[self.card.repetitions]
                self.card.repetitions += 1
                return True
            else:
                return False
