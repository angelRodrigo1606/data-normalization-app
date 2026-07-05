"""Widgets reutilizables para la interfaz gráfica."""

import tkinter as tk
from tkinter import ttk
from typing import Callable, List, Optional

import pandas as pd

from app.ui.theme import AppTheme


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
        for index, (_, row) in enumerate(display_df.iterrows()):
            values = [self._format_value(v) for v in row]
            tag = "even" if index % 2 == 0 else "odd"
            self.tree.insert("", tk.END, values=values, tags=(tag,))

        self.tree.tag_configure("even", background=AppTheme.SURFACE)
        self.tree.tag_configure("odd", background="#f9fafb")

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
            style="StepTitle.TLabel",
        )
        title_label.pack(anchor="w")

        if description:
            desc_label = ttk.Label(
                self,
                text=description,
                wraplength=750,
                style="Muted.TLabel",
            )
            desc_label.pack(anchor="w", pady=(2, 0))

        separator = ttk.Separator(self, orient="horizontal")
        separator.pack(fill=tk.X, pady=(8, 0))


class InfoCard(ttk.Frame):
    """Panel con fondo de superficie, borde y padding uniforme."""

    def __init__(
        self,
        parent: tk.Widget,
        title: Optional[str] = None,
        **kwargs,
    ) -> None:
        super().__init__(parent, style="Card.TFrame", **kwargs)
        self._inner = tk.Frame(self, background=AppTheme.SURFACE)
        self._inner.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        if title:
            title_label = tk.Label(
                self._inner,
                text=title,
                background=AppTheme.SURFACE,
                foreground=AppTheme.TEXT,
                font=(AppTheme.FONT_FAMILY, 11, "bold"),
                anchor="w",
            )
            title_label.pack(fill=tk.X, pady=(0, 8))

    def body(self) -> tk.Frame:
        """Devuelve el frame interno donde colocar el contenido."""
        return self._inner


class StatusBadge(ttk.Label):
    """Etiqueta coloreada según el estado (info, success, warning)."""

    def __init__(
        self,
        parent: tk.Widget,
        text: str = "",
        status: str = "info",
        **kwargs,
    ) -> None:
        style = self._style_for_status(status)
        super().__init__(parent, text=text, style=style, **kwargs)

    def set_status(self, text: str, status: str = "info") -> None:
        """Actualiza el texto y el estilo visual de la etiqueta."""
        style = self._style_for_status(status)
        self.configure(text=text, style=style)

    @staticmethod
    def _style_for_status(status: str) -> str:
        """Devuelve el nombre de estilo ttk asociado al estado."""
        mapping = {
            "info": "Info.TLabel",
            "success": "Success.TLabel",
            "warning": "Warning.TLabel",
            "error": "Error.TLabel",
        }
        return mapping.get(status, "Info.TLabel")


class PrimaryButton(ttk.Button):
    """Botón de acción principal."""

    def __init__(
        self,
        parent: tk.Widget,
        text: str = "",
        command: Optional[Callable[[], None]] = None,
        **kwargs,
    ) -> None:
        super().__init__(parent, text=text, command=command, style="Primary.TButton", **kwargs)


class SecondaryButton(ttk.Button):
    """Botón de acción secundaria."""

    def __init__(
        self,
        parent: tk.Widget,
        text: str = "",
        command: Optional[Callable[[], None]] = None,
        **kwargs,
    ) -> None:
        super().__init__(parent, text=text, command=command, style="Secondary.TButton", **kwargs)


class WizardStepper(ttk.Frame):
    """Indicador visual del progreso en el wizard."""

    def __init__(
        self,
        parent: tk.Widget,
        steps: List[str],
        current_index: int = 0,
    ) -> None:
        super().__init__(parent)
        self.steps = steps
        self.current_index = current_index
        self._circles: List[tk.Canvas] = []
        self._labels: List[tk.Label] = []
        self._build_ui()

    def _build_ui(self) -> None:
        """Construye el stepper con círculos y etiquetas."""
        for index, title in enumerate(self.steps):
            is_last = index == len(self.steps) - 1

            circle = tk.Canvas(
                self,
                width=24,
                height=24,
                background=AppTheme.BACKGROUND,
                highlightthickness=0,
            )
            circle.pack(side=tk.LEFT)
            self._circles.append(circle)

            label = tk.Label(
                self,
                text=title,
                background=AppTheme.BACKGROUND,
                foreground=AppTheme.TEXT_MUTED,
                font=(AppTheme.FONT_FAMILY, 9),
            )
            label.pack(side=tk.LEFT, padx=(4, 0))
            self._labels.append(label)

            if not is_last:
                line = tk.Frame(
                    self,
                    width=30,
                    height=2,
                    background=AppTheme.BORDER,
                )
                line.pack(side=tk.LEFT, padx=8)

        self._refresh()

    def set_current_index(self, index: int) -> None:
        """Actualiza el paso actual y repinta los componentes."""
        self.current_index = index
        self._refresh()

    def _refresh(self) -> None:
        """Pinta cada círculo y etiqueta según su estado."""
        for index, circle in enumerate(self._circles):
            circle.delete("all")
            if index < self.current_index:
                color = AppTheme.SUCCESS
                text_color = "#ffffff"
                label_color = AppTheme.TEXT
            elif index == self.current_index:
                color = AppTheme.PRIMARY
                text_color = "#ffffff"
                label_color = AppTheme.PRIMARY
            else:
                color = AppTheme.BORDER
                text_color = AppTheme.TEXT_MUTED
                label_color = AppTheme.TEXT_MUTED

            circle.create_oval(2, 2, 22, 22, fill=color, outline=color)
            circle.create_text(
                12,
                12,
                text=str(index + 1),
                fill=text_color,
                font=(AppTheme.FONT_FAMILY, 9, "bold"),
            )

            self._labels[index].configure(foreground=label_color)
