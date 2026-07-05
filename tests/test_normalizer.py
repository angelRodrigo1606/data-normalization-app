"""Tests para el motor de normalización."""

import pandas as pd
import pytest

from app.core.normalizer import apply_rules
from app.core.rules import (
    CaseOption,
    ColumnRules,
    EmptyHandling,
    RuleConfig,
    RuleType,
)


def test_trim_and_collapse_spaces() -> None:
    df = pd.DataFrame({"Nombre": ["  Ana  María  ", "  Carlos "]})
    rules = [
        ColumnRules(
            "Nombre",
            [RuleConfig(RuleType.TRIM), RuleConfig(RuleType.COLLAPSE_SPACES)],
        )
    ]
    result = apply_rules(df, rules)
    assert result["Nombre"].tolist() == ["Ana María", "Carlos"]


def test_change_case() -> None:
    df = pd.DataFrame({"Nombre": ["ana", "CARLOS", "maRía"]})
    rules = [
        ColumnRules(
            "Nombre",
            [RuleConfig(RuleType.CHANGE_CASE, case_option=CaseOption.TITLE)],
        )
    ]
    result = apply_rules(df, rules)
    assert result["Nombre"].tolist() == ["Ana", "Carlos", "María"]


def test_remove_special_chars() -> None:
    df = pd.DataFrame({"Texto": ["Hola@Mundo!", "Línea\nDos"]})
    rules = [
        ColumnRules(
            "Texto",
            [RuleConfig(RuleType.REMOVE_SPECIAL_CHARS)],
        )
    ]
    result = apply_rules(df, rules)
    assert result["Texto"].tolist() == ["HolaMundo", "Línea Dos"]


def test_normalize_dates_with_format() -> None:
    df = pd.DataFrame({"Fecha": ["15/01/2024", "15/02/2024"]})
    rules = [
        ColumnRules(
            "Fecha",
            [RuleConfig(RuleType.NORMALIZE_DATES, date_format="%d/%m/%Y")],
        )
    ]
    result = apply_rules(df, rules)
    assert pd.api.types.is_datetime64_any_dtype(result["Fecha"])
    assert result["Fecha"].dt.strftime("%Y-%m-%d").tolist() == [
        "2024-01-15",
        "2024-02-15",
    ]


def test_normalize_dates_inferred() -> None:
    df = pd.DataFrame({"Fecha": ["2024-01-15", "2024-02-15"]})
    rules = [
        ColumnRules(
            "Fecha",
            [RuleConfig(RuleType.NORMALIZE_DATES)],
        )
    ]
    result = apply_rules(df, rules)
    assert pd.api.types.is_datetime64_any_dtype(result["Fecha"])
    assert result["Fecha"].dt.strftime("%Y-%m-%d").tolist() == [
        "2024-01-15",
        "2024-02-15",
    ]


def test_convert_text_to_number() -> None:
    df = pd.DataFrame({"Edad": ["25", "  30  ", "abc"]})
    rules = [
        ColumnRules(
            "Edad",
            [RuleConfig(RuleType.CONVERT_TEXT_TO_NUMBER)],
        )
    ]
    result = apply_rules(df, rules)
    assert result["Edad"].iloc[0] == 25.0
    assert result["Edad"].iloc[1] == 30.0
    assert pd.isna(result["Edad"].iloc[2])


def test_drop_duplicates() -> None:
    df = pd.DataFrame({"A": ["x", "x", "y"], "B": [1, 2, 3]})
    rules = [ColumnRules("A", [RuleConfig(RuleType.DROP_DUPLICATES)])]
    result = apply_rules(df, rules)
    assert len(result) == 2
    assert result["A"].tolist() == ["x", "y"]


def test_fill_empty_with_value() -> None:
    df = pd.DataFrame({"A": ["x", None, "   "]})
    rules = [
        ColumnRules(
            "A",
            [RuleConfig(RuleType.FILL_EMPTY, empty_handling=EmptyHandling.FILL, fill_value="-")],
        )
    ]
    result = apply_rules(df, rules)
    assert result["A"].tolist() == ["x", "-", "-"]


def test_fill_empty_drop_row() -> None:
    df = pd.DataFrame({"A": ["x", None, "y"], "B": [1, 2, 3]})
    rules = [
        ColumnRules(
            "A",
            [RuleConfig(RuleType.FILL_EMPTY, empty_handling=EmptyHandling.DROP_ROW)],
        )
    ]
    result = apply_rules(df, rules)
    assert len(result) == 2
    assert result["B"].tolist() == [1, 3]
