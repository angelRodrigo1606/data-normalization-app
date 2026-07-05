"""Definición de reglas y tipos de normalización disponibles."""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class CaseOption(str, Enum):
    """Opciones de conversión de mayúsculas/minúsculas."""

    UPPER = "upper"
    LOWER = "lower"
    TITLE = "title"


class EmptyHandling(str, Enum):
    """Formas de gestionar valores vacíos."""

    KEEP = "keep"
    FILL = "fill"
    DROP_ROW = "drop_row"


class RuleType(str, Enum):
    """Tipos de reglas de normalización soportadas."""

    TRIM = "trim"
    COLLAPSE_SPACES = "collapse_spaces"
    CHANGE_CASE = "change_case"
    REMOVE_SPECIAL_CHARS = "remove_special_chars"
    NORMALIZE_DATES = "normalize_dates"
    CONVERT_TEXT_TO_NUMBER = "convert_text_to_number"
    DROP_DUPLICATES = "drop_duplicates"
    FILL_EMPTY = "fill_empty"


@dataclass
class RuleConfig:
    """Configuración individual de una regla aplicada a una columna."""

    rule_type: RuleType
    # Parámetros opcionales según la regla
    case_option: Optional[CaseOption] = None
    empty_handling: Optional[EmptyHandling] = None
    fill_value: Optional[str] = None
    date_format: Optional[str] = None


@dataclass
class ColumnRules:
    """Reglas asociadas a una columna específica."""

    column_name: str
    rules: List[RuleConfig] = field(default_factory=list)


# Descripciones legibles para la UI
RULE_LABELS = {
    RuleType.TRIM: "Eliminar espacios al inicio y final",
    RuleType.COLLAPSE_SPACES: "Reducir espacios consecutivos",
    RuleType.CHANGE_CASE: "Cambiar mayúsculas/minúsculas",
    RuleType.REMOVE_SPECIAL_CHARS: "Eliminar caracteres especiales",
    RuleType.NORMALIZE_DATES: "Normalizar fechas",
    RuleType.CONVERT_TEXT_TO_NUMBER: "Convertir texto a número",
    RuleType.DROP_DUPLICATES: "Eliminar registros duplicados",
    RuleType.FILL_EMPTY: "Gestionar valores vacíos",
}

CASE_LABELS = {
    CaseOption.UPPER: "MAYÚSCULAS",
    CaseOption.LOWER: "minúsculas",
    CaseOption.TITLE: "Formato Título",
}

EMPTY_LABELS = {
    EmptyHandling.KEEP: "Dejar vacíos",
    EmptyHandling.FILL: "Rellenar con valor",
    EmptyHandling.DROP_ROW: "Eliminar fila",
}
