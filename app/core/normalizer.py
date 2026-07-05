"""Motor de normalización de datos tabulares."""

import re
from typing import List

import pandas as pd

from app.core.rules import CaseOption, EmptyHandling, RuleConfig, RuleType


def _apply_trim(series: pd.Series) -> pd.Series:
    """Elimina espacios al inicio y final del texto."""
    if series.dtype == object or pd.api.types.is_string_dtype(series):
        return series.astype(str).str.strip()
    return series


def _apply_collapse_spaces(series: pd.Series) -> pd.Series:
    """Reduce múltiples espacios consecutivos a uno solo."""
    if series.dtype == object or pd.api.types.is_string_dtype(series):
        return series.astype(str).apply(lambda x: re.sub(r"\s+", " ", x))
    return series


def _apply_change_case(series: pd.Series, case_option: CaseOption) -> pd.Series:
    """Convierte el texto a mayúsculas, minúsculas o formato título."""
    s = series.astype(str)
    if case_option == CaseOption.UPPER:
        return s.str.upper()
    if case_option == CaseOption.LOWER:
        return s.str.lower()
    if case_option == CaseOption.TITLE:
        return s.str.title()
    return series


def _apply_remove_special_chars(series: pd.Series) -> pd.Series:
    """Elimina caracteres especiales y saltos de línea, dejando letras, números y espacios."""
    return (
        series.astype(str)
        .str.replace(r"[^a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s]", "", regex=True)
        .str.replace(r"[\r\n]+", " ", regex=True)
    )


def _apply_normalize_dates(
    series: pd.Series, date_format: str | None = None
) -> pd.Series:
    """Normaliza valores a tipo fecha."""
    if date_format:
        return pd.to_datetime(series, format=date_format, errors="coerce")
    return pd.to_datetime(series, dayfirst=False, errors="coerce")


def _apply_convert_text_to_number(series: pd.Series) -> pd.Series:
    """Convierte valores de texto a numéricos."""
    cleaned = series.astype(str).str.strip()
    return pd.to_numeric(cleaned, errors="coerce")


def _apply_fill_empty(
    df: pd.DataFrame,
    column: str,
    handling: EmptyHandling,
    fill_value: str | None = None,
) -> pd.DataFrame:
    """Gestiona valores vacíos en una columna según la opción seleccionada."""
    if handling == EmptyHandling.KEEP:
        return df

    if handling == EmptyHandling.FILL:
        if fill_value is None:
            raise ValueError(
                "Se requiere un valor de relleno para la regla fill_empty."
            )
        df[column] = df[column].fillna(fill_value)
        # También rellenar cadenas vacías
        df[column] = df[column].replace(r"^\s*$", fill_value, regex=True)
        return df

    if handling == EmptyHandling.DROP_ROW:
        mask = df[column].isna() | (df[column].astype(str).str.strip() == "")
        return df[~mask].reset_index(drop=True)

    return df


def apply_rules(df: pd.DataFrame, column_rules: List) -> pd.DataFrame:
    """Aplica un conjunto de reglas de normalización a un DataFrame.

    Args:
        df: DataFrame con los datos originales.
        column_rules: Lista de objetos ColumnRules con las reglas por columna.

    Returns:
        Nuevo DataFrame con las transformaciones aplicadas.
    """
    from app.core.rules import ColumnRules

    result = df.copy()
    duplicate_columns: List[str] = []

    for column_rule in column_rules:
        if not isinstance(column_rule, ColumnRules):
            continue

        column = column_rule.column_name
        if column not in result.columns:
            continue

        for config in column_rule.rules:
            if not isinstance(config, RuleConfig):
                continue

            rule_type = config.rule_type

            if rule_type == RuleType.TRIM:
                result[column] = _apply_trim(result[column])
            elif rule_type == RuleType.COLLAPSE_SPACES:
                result[column] = _apply_collapse_spaces(result[column])
            elif rule_type == RuleType.CHANGE_CASE:
                result[column] = _apply_change_case(result[column], config.case_option)
            elif rule_type == RuleType.REMOVE_SPECIAL_CHARS:
                result[column] = _apply_remove_special_chars(result[column])
            elif rule_type == RuleType.NORMALIZE_DATES:
                result[column] = _apply_normalize_dates(
                    result[column], config.date_format
                )
            elif rule_type == RuleType.CONVERT_TEXT_TO_NUMBER:
                result[column] = _apply_convert_text_to_number(result[column])
            elif rule_type == RuleType.FILL_EMPTY:
                result = _apply_fill_empty(
                    result,
                    column,
                    config.empty_handling,
                    config.fill_value,
                )
            elif rule_type == RuleType.DROP_DUPLICATES:
                duplicate_columns.append(column)

    if duplicate_columns:
        unique_columns = list(dict.fromkeys(duplicate_columns))
        result = result.drop_duplicates(subset=unique_columns).reset_index(drop=True)

    return result
