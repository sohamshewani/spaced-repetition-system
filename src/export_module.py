from src.data_models import Card
import pandas as pd

from typing import List

class ExportModule:
    def export_to_markdown(self, cards: List[Card]) -> str:
        # Convert each card to Markdown format
        markdown_cards = [f'**{card.question}**
{card.answer}
' for card in cards]
        # Combine all cards into a single string
        return '
'.join(markdown_cards)
