"""Configuración centralizada del tema visual de la aplicación.

Este módulo agrupa la paleta de colores, tipografía, espaciado y estilos
personalizados de ttk para mantener una apariencia coherente en toda la UI.
"""

import tkinter as tk
from tkinter import ttk
from typing import Optional


class AppTheme:
    """Tema visual de la aplicación.

    Centraliza colores, fuentes, espaciados y estilos ttk personalizados.
    Se debe instanciar una vez al inicio de la aplicación, preferentemente
    después de crear la ventana raíz de Tkinter.
    """

    # Paleta de colores.
    BACKGROUND = "#f7f8fa"
    SURFACE = "#ffffff"
    PRIMARY = "#2563eb"
    PRIMARY_HOVER = "#1d4ed8"
    PRIMARY_LIGHT = "#dbeafe"
    TEXT = "#1f2937"
    TEXT_MUTED = "#6b7280"
    BORDER = "#e5e7eb"
    SUCCESS = "#16a34a"
    SUCCESS_LIGHT = "#dcfce7"
    WARNING = "#d97706"
    WARNING_LIGHT = "#fef3c7"
    ERROR = "#dc2626"
    ERROR_LIGHT = "#fee2e2"

    # Tipografía.
    FONT_FAMILY = "Helvetica"
    FONT_MONO = "Courier"

    def __init__(self, root: tk.Tk) -> None:
        """Aplica el tema a la ventana raíz indicada.

        Args:
            root: Ventana principal de Tkinter.
        """
        self.root = root
        self.style = ttk.Style(root)
        self.style.theme_use("clam")

        self._configure_root()
        self._configure_labels()
        self._configure_buttons()
        self._configure_frames()
        self._configure_entries()
        self._configure_comboboxes()
        self._configure_treeview()
        self._configure_labelframes()

    def _configure_root(self) -> None:
        """Configura el fondo general de la ventana."""
        self.root.configure(background=self.BACKGROUND)

    def _configure_labels(self) -> None:
        """Configura los estilos de etiquetas."""
        self.style.configure(
            "TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=(self.FONT_FAMILY, 10),
        )
        self.style.configure(
            "Title.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=(self.FONT_FAMILY, 16, "bold"),
        )
        self.style.configure(
            "StepTitle.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=(self.FONT_FAMILY, 14, "bold"),
        )
        self.style.configure(
            "Muted.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT_MUTED,
            font=(self.FONT_FAMILY, 10),
        )
        self.style.configure(
            "Small.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT_MUTED,
            font=(self.FONT_FAMILY, 9),
        )
        self.style.configure(
            "Mono.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=(self.FONT_MONO, 10),
        )
        self.style.configure(
            "CardTitle.TLabel",
            background=self.SURFACE,
            foreground=self.TEXT,
            font=(self.FONT_FAMILY, 11, "bold"),
        )
        self.style.configure(
            "Info.TLabel",
            background=self.PRIMARY_LIGHT,
            foreground=self.PRIMARY,
            font=(self.FONT_FAMILY, 10, "bold"),
        )
        self.style.configure(
            "Success.TLabel",
            background=self.SUCCESS_LIGHT,
            foreground=self.SUCCESS,
            font=(self.FONT_FAMILY, 10, "bold"),
        )
        self.style.configure(
            "Warning.TLabel",
            background=self.WARNING_LIGHT,
            foreground=self.WARNING,
            font=(self.FONT_FAMILY, 10, "bold"),
        )
        self.style.configure(
            "Error.TLabel",
            background=self.ERROR_LIGHT,
            foreground=self.ERROR,
            font=(self.FONT_FAMILY, 10, "bold"),
        )

    def _configure_buttons(self) -> None:
        """Configura los estilos de botones."""
        self.style.configure(
            "TButton",
            font=(self.FONT_FAMILY, 10),
            padding=6,
        )
        self.style.configure(
            "Primary.TButton",
            font=(self.FONT_FAMILY, 10, "bold"),
            foreground="#ffffff",
            background=self.PRIMARY,
        )
        self.style.map(
            "Primary.TButton",
            background=[("active", self.PRIMARY_HOVER), ("disabled", self.BORDER)],
            foreground=[("disabled", self.TEXT_MUTED)],
        )
        self.style.configure(
            "Secondary.TButton",
            font=(self.FONT_FAMILY, 10),
            foreground=self.TEXT,
            background=self.SURFACE,
        )
        self.style.map(
            "Secondary.TButton",
            background=[("active", self.BORDER), ("disabled", self.BORDER)],
            foreground=[("disabled", self.TEXT_MUTED)],
        )

    def _configure_frames(self) -> None:
        """Configura los estilos de marcos y tarjetas."""
        self.style.configure(
            "TFrame",
            background=self.BACKGROUND,
        )
        self.style.configure(
            "Card.TFrame",
            background=self.SURFACE,
            relief="flat",
        )

    def _configure_entries(self) -> None:
        """Configura los estilos de campos de texto."""
        self.style.configure(
            "TEntry",
            font=(self.FONT_FAMILY, 10),
            padding=4,
        )

    def _configure_comboboxes(self) -> None:
        """Configura los estilos de comboboxes."""
        self.style.configure(
            "TCombobox",
            font=(self.FONT_FAMILY, 10),
            padding=4,
        )

    def _configure_treeview(self) -> None:
        """Configura los estilos de Treeview para las tablas."""
        self.style.configure(
            "Treeview",
            background=self.SURFACE,
            foreground=self.TEXT,
            fieldbackground=self.SURFACE,
            rowheight=24,
            font=(self.FONT_FAMILY, 10),
        )
        self.style.configure(
            "Treeview.Heading",
            background=self.PRIMARY,
            foreground="#ffffff",
            font=(self.FONT_FAMILY, 10, "bold"),
            padding=6,
        )
        self.style.map(
            "Treeview",
            background=[("selected", self.PRIMARY_LIGHT)],
            foreground=[("selected", self.TEXT)],
        )

    def _configure_labelframes(self) -> None:
        """Configura los estilos de LabelFrame."""
        self.style.configure(
            "TLabelframe",
            background=self.SURFACE,
            borderwidth=1,
            relief="solid",
        )
        self.style.configure(
            "TLabelframe.Label",
            background=self.SURFACE,
            foreground=self.TEXT,
            font=(self.FONT_FAMILY, 10, "bold"),
        )

    @classmethod
    def apply(cls, root: tk.Tk) -> "AppTheme":
        """Aplica el tema a la ventana raíz y devuelve la instancia creada.

        Args:
            root: Ventana principal de Tkinter.

        Returns:
            Instancia del tema aplicado.
        """
        return cls(root)


def get_padding(size: str = "md") -> int:
    """Devuelve un valor de padding coherente con el tamaño solicitado.

    Args:
        size: Tamaño del padding: "xs", "sm", "md" o "lg".

    Returns:
        Valor entero de padding.
    """
    mapping = {
        "xs": 2,
        "sm": 5,
        "md": 10,
        "lg": 15,
    }
    return mapping.get(size, 10)
