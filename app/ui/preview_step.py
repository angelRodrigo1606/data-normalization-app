"""Paso 2: vista previa de los datos originales."""

import tkinter as tk
from tkinter import ttk

from app.ui.base import WizardStep
from app.ui.widgets import DataTable, StepHeader


class PreviewStep(WizardStep):
    """Paso para visualizar los datos cargados antes de normalizarlos."""

    def __init__(self, parent: tk.Widget, state, controller) -> None:
        super().__init__(parent, state, controller)
        self._build_ui()

    def _build_ui(self) -> None:
        header = StepHeader(
            self,
            title="Vista previa de los datos",
            description="Revisa los datos originales tal como fueron cargados desde Excel.",
        )
        header.pack(fill=tk.X, pady=(0, 15))

        self.table = DataTable(self, max_rows=100)
        self.table.pack(fill=tk.BOTH, expand=True)

        self.status_var = tk.StringVar(value="")
        status = ttk.Label(self, textvariable=self.status_var)
        status.pack(anchor="w", pady=(5, 0))

    def on_show(self) -> None:
        df = self.state.original_df
        if df is not None:
            self.table.set_dataframe(df)
            self.status_var.set(
                f"Mostrando hasta 100 de {len(df)} filas y {len(df.columns)} columnas."
            )
        else:
            self.status_var.set("No hay datos cargados.")
