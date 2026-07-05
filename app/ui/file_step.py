"""Paso 1: carga de archivo y selección de hoja."""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from app.core.loader import list_sheets, load_sheet
from app.ui.base import WizardStep
from app.ui.theme import AppTheme
from app.ui.widgets import InfoCard, PrimaryButton, StatusBadge, StepHeader


class FileStep(WizardStep):
    """Paso para seleccionar el archivo Excel y la hoja a procesar."""

    def __init__(self, parent: tk.Widget, state, controller) -> None:
        super().__init__(parent, state, controller)
        self._build_ui()

    def _build_ui(self) -> None:
        header = StepHeader(
            self,
            title="Cargar archivo Excel",
            description="Selecciona un archivo .xlsx y la hoja que deseas normalizar.",
        )
        header.pack(fill=tk.X, pady=(0, 15))

        card = InfoCard(self, title="Archivo y hoja")
        card.pack(fill=tk.X)

        form = ttk.Frame(card.body())
        form.pack(fill=tk.X)

        ttk.Label(form, text="Archivo:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.file_var = tk.StringVar()
        file_entry = ttk.Entry(form, textvariable=self.file_var, state="readonly", width=60)
        file_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        browse_btn = PrimaryButton(form, text="Seleccionar...", command=self._browse_file)
        browse_btn.grid(row=0, column=2, padx=5, pady=5)

        ttk.Label(form, text="Hoja:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.sheet_var = tk.StringVar()
        self.sheet_combo = ttk.Combobox(
            form,
            textvariable=self.sheet_var,
            state="readonly",
            width=57,
        )
        self.sheet_combo.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
        self.sheet_combo.bind("<<ComboboxSelected>>", self._on_sheet_selected)

        form.columnconfigure(1, weight=1)

        self.status_badge = StatusBadge(
            card.body(),
            text="Ningún archivo cargado.",
            status="warning",
        )
        self.status_badge.pack(anchor="w", padx=5, pady=(15, 0))

    def _browse_file(self) -> None:
        file_path = filedialog.askopenfilename(
            title="Seleccionar archivo Excel",
            filetypes=[("Archivos Excel", "*.xlsx")],
        )
        if not file_path:
            return

        try:
            sheets = list_sheets(file_path)
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{exc}")
            return

        self.file_var.set(file_path)
        self.sheet_combo["values"] = sheets
        if sheets:
            self.sheet_combo.current(0)
            self._load_selected_sheet()

    def _on_sheet_selected(self, _event=None) -> None:
        self._load_selected_sheet()

    def _load_selected_sheet(self) -> None:
        file_path = self.file_var.get()
        sheet_name = self.sheet_var.get()
        if not file_path or not sheet_name:
            return

        try:
            df = load_sheet(file_path, sheet_name)
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudo cargar la hoja:\n{exc}")
            return

        self.state.current_file_path = file_path
        self.state.current_sheet = sheet_name
        self.state.original_df = df
        self.state.normalized_df = None
        self.state.column_rules = []

        self.status_badge.set_status(
            text=(
                f"Archivo: {Path(file_path).name}  |  "
                f"Hoja: {sheet_name}  |  "
                f"Filas: {len(df)}  |  Columnas: {len(df.columns)}"
            ),
            status="success",
        )

    def can_proceed(self) -> bool:
        if not self.state.current_file_path or self.state.original_df is None:
            messagebox.showwarning(
                "Archivo requerido",
                "Debes seleccionar un archivo Excel y una hoja antes de continuar.",
            )
            return False
        return True
