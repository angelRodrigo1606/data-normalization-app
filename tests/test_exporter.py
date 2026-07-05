"""Tests para el módulo de exportación de archivos Excel."""

from pathlib import Path

import pandas as pd
import pytest

from app.core.exporter import (
    OriginalFileOverwriteError,
    export_dataframe,
)


FIXTURES_DIR = Path(__file__).parent / "fixtures"
SAMPLE_FILE = FIXTURES_DIR / "sample.xlsx"


def test_export_dataframe_creates_file(tmp_path: Path) -> None:
    df = pd.DataFrame({"A": [1, 2], "B": ["x", "y"]})
    output = tmp_path / "output.xlsx"

    result = export_dataframe(df, str(output))

    assert Path(result).exists()
    reloaded = pd.read_excel(result)
    assert reloaded.equals(df)


def test_export_prevents_overwriting_original() -> None:
    df = pd.DataFrame({"A": [1]})
    with pytest.raises(OriginalFileOverwriteError):
        export_dataframe(df, str(SAMPLE_FILE), original_path=str(SAMPLE_FILE))


def test_export_default_sheet_name(tmp_path: Path) -> None:
    df = pd.DataFrame({"A": [1]})
    output = tmp_path / "out.xlsx"
    export_dataframe(df, str(output))

    excel = pd.ExcelFile(str(output))
    assert excel.sheet_names == ["Normalizado"]
