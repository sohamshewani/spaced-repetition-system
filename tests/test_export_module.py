import pytest
from src.export_module import ExportModule
from src.data_models import Card

@pytest.fixture
def export_module(sample_cards) -> ExportModule:
    return ExportModule()

def test_export_to_markdown(export_module, sample_cards):
    markdown_output = export_module.export_to_markdown(sample_cards)
    assert isinstance(markdown_output, str)
