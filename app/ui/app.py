"""Ventana principal y contenedor del flujo de pasos."""

import tkinter as tk
from tkinter import ttk
from typing import List

from app.ui.base import AppState
from app.ui.file_step import FileStep
from app.ui.preview_step import PreviewStep
from app.ui.result_step import ResultStep
from app.ui.rules_step import RulesStep
from app.ui.theme import AppTheme
from app.ui.widgets import PrimaryButton, SecondaryButton, WizardStepper


class NormalizerApp(ttk.Frame):
    """Frame principal que contiene el wizard de normalización."""

    STEP_TITLES = [
        "Cargar",
        "Vista previa",
        "Reglas",
        "Resultado",
    ]

    def __init__(self, parent: tk.Widget) -> None:
        super().__init__(parent)
        self.state = AppState()
        self.current_step_index = 0

        self.steps: List[ttk.Frame] = []
        self.step_classes = [FileStep, PreviewStep, RulesStep, ResultStep]

        self._build_header()
        self._build_content()
        self._build_navigation()
        self._refresh_step()

    def _build_header(self) -> None:
        header = ttk.Frame(self)
        header.pack(fill=tk.X, pady=(0, 15))

        title = ttk.Label(
            header,
            text="Normalizador de datos Excel",
            style="Title.TLabel",
        )
        title.pack(side=tk.LEFT)

        self.stepper = WizardStepper(header, steps=self.STEP_TITLES)
        self.stepper.pack(side=tk.RIGHT)

    def _build_content(self) -> None:
        self.content_frame = ttk.Frame(self)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        for step_class in self.step_classes:
            step = step_class(self.content_frame, self.state, self)
            step.pack(fill=tk.BOTH, expand=True)
            self.steps.append(step)

    def _build_navigation(self) -> None:
        nav = ttk.Frame(self)
        nav.pack(fill=tk.X, pady=(15, 0))

        self.prev_button = SecondaryButton(
            nav,
            text="← Anterior",
            command=self.go_to_previous_step,
        )
        self.prev_button.pack(side=tk.LEFT)

        self.next_button = PrimaryButton(
            nav,
            text="Siguiente →",
            command=self.go_to_next_step,
        )
        self.next_button.pack(side=tk.RIGHT)

        self._refresh_step()

    def _refresh_step(self) -> None:
        for index, step in enumerate(self.steps):
            if index == self.current_step_index:
                step.pack(fill=tk.BOTH, expand=True)
                step.on_show()
            else:
                step.pack_forget()

        self.stepper.set_current_index(self.current_step_index)

        can_go_back = self.current_step_index > 0
        self.prev_button.config(
            state=tk.NORMAL if can_go_back else tk.DISABLED
        )

        is_last = self.current_step_index == len(self.steps) - 1
        self.next_button.config(text="Finalizar" if is_last else "Siguiente →")

        # Actualiza el tooltip al pasar sobre el botón deshabilitado.
        if can_go_back:
            self.prev_button.config(cursor="hand2")
        else:
            self.prev_button.config(cursor="no")

    def go_to_next_step(self) -> None:
        current_step = self.steps[self.current_step_index]
        if not current_step.can_proceed():
            return

        current_step.on_leave()

        if self.current_step_index < len(self.steps) - 1:
            self.current_step_index += 1
            self._refresh_step()
        else:
            self.event_generate("<<ApplicationFinished>>")

    def go_to_previous_step(self) -> None:
        if self.current_step_index > 0:
            self.steps[self.current_step_index].on_leave()
            self.current_step_index -= 1
            self._refresh_step()

    def go_to_step(self, index: int) -> None:
        if 0 <= index < len(self.steps):
            self.steps[self.current_step_index].on_leave()
            self.current_step_index = index
            self._refresh_step()
