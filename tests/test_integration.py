"""Tests de integración del flujo completo de normalización."""

from pathlib import Path

import pandas as pd

from app.core.exporter import export_dataframe
from app.core.loader import load_sheet
from app.core.normalizer import apply_rules
from app.core.rules import (
    CaseOption,
    ColumnRules,
    EmptyHandling,
    RuleConfig,
    RuleType,
)


FIXTURES_DIR = Path(__file__).parent / "fixtures"
SAMPLE_FILE = FIXTURES_DIR / "sample.xlsx"


def test_full_normalization_flow(tmp_path: Path) -> None:
    df = load_sheet(str(SAMPLE_FILE), "Hoja1")

    rules = [
        ColumnRules(
            "Nombre",
            [
                RuleConfig(RuleType.TRIM),
                RuleConfig(RuleType.CHANGE_CASE, case_option=CaseOption.TITLE),
            ],
        ),
        ColumnRules(
            "Edad",
            [RuleConfig(RuleType.CONVERT_TEXT_TO_NUMBER)],
        ),
        ColumnRules(
            "Notas",
            [RuleConfig(RuleType.COLLAPSE_SPACES)],
        ),
        ColumnRules(
            "Email",
            [RuleConfig(RuleType.DROP_DUPLICATES)],
        ),
    ]

    normalized = apply_rules(df, rules)
    assert len(normalized) < len(df)
    assert normalized["Nombre"].tolist() == ["Ana", "Carlos", "María", "Luis"]

    output = tmp_path / "integrated.xlsx"
    exported = export_dataframe(normalized, str(output), original_path=str(SAMPLE_FILE))

    reloaded = pd.read_excel(exported)
    assert len(reloaded) == len(normalized)
    assert list(reloaded.columns) == list(df.columns)
