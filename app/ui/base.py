"""Clases base y estado compartido del wizard."""

import tkinter as tk
from tkinter import ttk
from typing import List, Optional

import pandas as pd

from app.core.rules import ColumnRules


class AppState:
    """Estado compartido entre los pasos del wizard."""

    def __init__(self) -> None:
        self.current_file_path: str = ""
        self.current_sheet: str = ""
        self.original_df: Optional[pd.DataFrame] = None
        self.normalized_df: Optional[pd.DataFrame] = None
        self.column_rules: List[ColumnRules] = []


class WizardStep(ttk.Frame):
    """Clase base para cada paso del wizard."""

    def __init__(
        self,
        parent: tk.Widget,
        state: AppState,
        controller,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.controller = controller

    def on_show(self) -> None:
        """Se ejecuta cuando el paso se vuelve visible."""
        pass

    def on_leave(self) -> None:
        """Se ejecuta antes de salir del paso."""
        pass

    def can_proceed(self) -> bool:
        """Indica si se puede avanzar al siguiente paso."""
        return True
