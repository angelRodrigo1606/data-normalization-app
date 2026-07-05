"""Ventana principal y contenedor del flujo de pasos."""

import tkinter as tk
from tkinter import ttk


class NormalizerApp(ttk.Frame):
    """Frame principal que contiene el wizard de normalización."""

    def __init__(self, parent: tk.Widget) -> None:
        super().__init__(parent)
        self.current_file_path: str = ""
        self.current_sheet: str = ""

        self._build_header()
        self._build_content()

    def _build_header(self) -> None:
        header = ttk.Frame(self)
        header.pack(fill=tk.X, pady=(0, 10))

        title = ttk.Label(
            header,
            text="Normalizador de datos Excel",
            font=("Helvetica", 16, "bold"),
        )
        title.pack(side=tk.LEFT)

    def _build_content(self) -> None:
        placeholder = ttk.Label(
            self,
            text="Bienvenido. La aplicación se construirá en los siguientes pasos.",
            anchor="center",
        )
        placeholder.pack(fill=tk.BOTH, expand=True)
