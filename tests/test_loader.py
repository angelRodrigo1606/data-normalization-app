"""Tests para el módulo de carga de archivos Excel."""

from pathlib import Path

import pandas as pd
import pytest

from app.core.loader import list_sheets, load_sheet


FIXTURES_DIR = Path(__file__).parent / "fixtures"
SAMPLE_FILE = FIXTURES_DIR / "sample.xlsx"


def test_list_sheets_returns_expected_sheets() -> None:
    sheets = list_sheets(str(SAMPLE_FILE))
    assert sheets == ["Hoja1", "Hoja2"]


def test_list_sheets_raises_when_file_missing() -> None:
    with pytest.raises(FileNotFoundError):
        list_sheets("no_existe.xlsx")


def test_load_sheet_returns_dataframe_with_headers() -> None:
    df = load_sheet(str(SAMPLE_FILE), "Hoja1")
    assert isinstance(df, pd.DataFrame)
    assert list(df.columns) == ["Nombre", "Email", "Edad", "Fecha", "Notas"]
    assert len(df) == 5


def test_load_sheet_raises_when_sheet_missing() -> None:
    with pytest.raises(ValueError, match="no existe"):
        load_sheet(str(SAMPLE_FILE), "Inexistente")


def test_load_sheet_second_sheet() -> None:
    df = load_sheet(str(SAMPLE_FILE), "Hoja2")
    assert len(df) == 2
