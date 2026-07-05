"""Paso 4: previsualización y exportación del resultado."""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from app.core.exporter import OriginalFileOverwriteError, export_dataframe
from app.ui.base import WizardStep
from app.ui.theme import AppTheme
from app.ui.widgets import DataTable, InfoCard, PrimaryButton, StatusBadge, StepHeader


class ResultStep(WizardStep):
    """Paso para visualizar los datos normalizados y exportarlos."""

    def __init__(self, parent: tk.Widget, state, controller) -> None:
        super().__init__(parent, state, controller)
        self._build_ui()

    def _build_ui(self) -> None:
        header = StepHeader(
            self,
            title="Resultado y exportación",
            description="Revisa el resultado final y exporta un nuevo archivo Excel.",
        )
        header.pack(fill=tk.X, pady=(0, 15))

        controls = ttk.Frame(self)
        controls.pack(fill=tk.X, pady=(0, 10))

        export_btn = PrimaryButton(
            controls,
            text="Exportar archivo Excel",
            command=self._export_file,
        )
        export_btn.pack(side=tk.LEFT)

        self.status_badge = StatusBadge(controls, text="", status="info")
        self.status_badge.pack(side=tk.LEFT, padx=(15, 0))

        metrics_card = InfoCard(self, title="Resumen")
        metrics_card.pack(fill=tk.X, pady=(0, 10))

        self.metrics_label = tk.Label(
            metrics_card.body(),
            text="No hay datos normalizados para mostrar.",
            background=AppTheme.SURFACE,
            foreground=AppTheme.TEXT_MUTED,
            font=(AppTheme.FONT_FAMILY, 10),
            anchor="w",
        )
        self.metrics_label.pack(fill=tk.X)

        table_card = InfoCard(self, title="Datos normalizados")
        table_card.pack(fill=tk.BOTH, expand=True)

        self.table = DataTable(table_card.body(), max_rows=100)
        self.table.pack(fill=tk.BOTH, expand=True)

    def on_show(self) -> None:
        df = self.state.normalized_df
        if df is not None:
            self.table.set_dataframe(df)
            original_len = len(self.state.original_df) if self.state.original_df is not None else 0
            metrics_text = (
                f"Filas originales: {original_len}  |  "
                f"Filas resultantes: {len(df)}  |  "
                f"Columnas: {len(df.columns)}"
            )
            self.metrics_label.configure(
                text=metrics_text,
                foreground=AppTheme.TEXT,
                font=(AppTheme.FONT_MONO, 11, "bold"),
            )
            self.status_badge.set_status(
                text="Listo para exportar.",
                status="success",
            )
        else:
            self.metrics_label.configure(
                text="No hay datos normalizados para mostrar.",
                foreground=AppTheme.TEXT_MUTED,
                font=(AppTheme.FONT_FAMILY, 10),
            )
            self.status_badge.set_status(
                text="Sin datos normalizados.",
                status="warning",
            )

    def _export_file(self) -> None:
        df = self.state.normalized_df
        if df is None:
            messagebox.showwarning("Sin datos", "No hay datos normalizados para exportar.")
            return

        default_name = self._suggest_output_name()
        output_path = filedialog.asksaveasfilename(
            title="Guardar archivo normalizado",
            defaultextension=".xlsx",
            filetypes=[("Archivos Excel", "*.xlsx")],
            initialfile=default_name,
        )
        if not output_path:
            return

        try:
            exported_path = export_dataframe(
                df,
                output_path,
                original_path=self.state.current_file_path,
            )
        except OriginalFileOverwriteError:
            messagebox.showerror(
                "Sobrescritura no permitida",
                "No puedes sobrescribir el archivo original. Elige otro nombre o ubicación.",
            )
            return
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudo exportar el archivo:\n{exc}")
            return

        self.status_badge.set_status(
            text=f"Exportado: {Path(exported_path).name}",
            status="success",
        )
        messagebox.showinfo(
            "Exportación exitosa",
            f"El archivo se guardó correctamente:\n{exported_path}",
        )

    def _suggest_output_name(self) -> str:
        if not self.state.current_file_path:
            return "normalizado.xlsx"
        original = Path(self.state.current_file_path)
        return f"{original.stem}_normalizado.xlsx"

    def can_proceed(self) -> bool:
        return True
