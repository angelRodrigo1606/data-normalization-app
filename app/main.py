"""Punto de entrada de la aplicación."""

import tkinter as tk
from tkinter import ttk

from app.ui.app import NormalizerApp


def main() -> None:
    """Inicia la aplicación de normalización de datos."""
    root = tk.Tk()
    root.title("Data Normalization App")
    root.geometry("900x650")
    root.minsize(800, 550)

    style = ttk.Style(root)
    style.theme_use("clam")

    app = NormalizerApp(root)
    app.pack(fill=tk.BOTH, expand=True)

    root.mainloop()


if __name__ == "__main__":
    main()
