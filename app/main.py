"""Punto de entrada de la aplicación."""

import tkinter as tk

from app.ui.app import NormalizerApp
from app.ui.theme import AppTheme


def main() -> None:
    """Inicia la aplicación de normalización de datos."""
    root = tk.Tk()
    root.title("Data Normalization App")
    root.geometry("900x650")
    root.minsize(800, 550)

    AppTheme.apply(root)

    app = NormalizerApp(root)
    app.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

    root.mainloop()


if __name__ == "__main__":
    main()
