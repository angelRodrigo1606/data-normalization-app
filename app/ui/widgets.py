"""Widgets reutilizables para la interfaz gráfica."""

import tkinter as tk
from tkinter import ttk
from typing import List

import pandas as pd


class DataTable(ttk.Frame):
    """Tabla para visualizar DataFrames usando Treeview."""

    def __init__(
        self,
        parent: tk.Widget,
        max_rows: int = 100,
    ) -> None:
        super().__init__(parent)
        self.max_rows = max_rows

        self.tree = ttk.Treeview(
            self,
            show="headings",
            selectmode="browse",
        )
        self.tree.grid(row=0, column=0, sticky="nsew")

        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        vsb.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=vsb.set)

        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        hsb.grid(row=1, column=0, sticky="ew")
        self.tree.configure(xscrollcommand=hsb.set)

        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def set_dataframe(self, df: pd.DataFrame) -> None:
        """Carga un DataFrame en la tabla."""
        self.tree.delete(*self.tree.get_children())

        self.tree["columns"] = list(df.columns)
        for col in df.columns:
            self.tree.heading(col, text=str(col))
            self.tree.column(col, width=100, anchor="w")

        display_df = df.head(self.max_rows)
        for _, row in display_df.iterrows():
            values = [self._format_value(v) for v in row]
            self.tree.insert("", tk.END, values=values)

    def _format_value(self, value) -> str:
        """Formatea un valor para mostrar en la tabla."""
        if pd.isna(value):
            return ""
        if isinstance(value, pd.Timestamp):
            return value.strftime("%Y-%m-%d")
        return str(value)


class StepHeader(ttk.Frame):
    """Encabezado descriptivo para cada paso del wizard."""

    def __init__(
        self,
        parent: tk.Widget,
        title: str,
        description: str = "",
    ) -> None:
        super().__init__(parent)
        title_label = ttk.Label(
            self,
            text=title,
            font=("Helvetica", 14, "bold"),
        )
        title_label.pack(anchor="w")

        if description:
            desc_label = ttk.Label(self, text=description, wraplength=750)
            desc_label.pack(anchor="w", pady=(2, 0))
