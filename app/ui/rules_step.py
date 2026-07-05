"""Paso 3: configuración de reglas de normalización por columna."""

import tkinter as tk
from tkinter import messagebox, ttk

from app.core.normalizer import apply_rules
from app.core.rules import (
    RULE_LABELS,
    CASE_LABELS,
    EMPTY_LABELS,
    CaseOption,
    ColumnRules,
    EmptyHandling,
    RuleConfig,
    RuleType,
)
from app.ui.base import WizardStep
from app.ui.theme import AppTheme
from app.ui.widgets import DataTable, InfoCard, PrimaryButton, StatusBadge, StepHeader


class RulesStep(WizardStep):
    """Paso para configurar y aplicar reglas de normalización."""

    RULES_WITH_OPTIONS = {
        RuleType.CHANGE_CASE,
        RuleType.FILL_EMPTY,
        RuleType.NORMALIZE_DATES,
    }

    RULE_TOOLTIPS = {
        RuleType.TRIM: "Elimina espacios en blanco al inicio y final del texto.",
        RuleType.COLLAPSE_SPACES: "Convierte varios espacios seguidos en uno solo.",
        RuleType.CHANGE_CASE: "Transforma el texto a mayúsculas, minúsculas o formato título.",
        RuleType.REMOVE_SPECIAL_CHARS: "Elimina caracteres que no sean letras, números ni espacios.",
        RuleType.NORMALIZE_DATES: "Convierte fechas a un formato uniforme.",
        RuleType.CONVERT_TEXT_TO_NUMBER: "Intenta convertir texto numérico a números.",
        RuleType.DROP_DUPLICATES: "Elimina filas con valores duplicados en esta columna.",
        RuleType.FILL_EMPTY: "Rellena o elimina filas con valores vacíos.",
    }

    def __init__(self, parent: tk.Widget, state, controller) -> None:
        super().__init__(parent, state, controller)
        self._column_widgets: dict = {}
        self._build_ui()

    def _build_ui(self) -> None:
        header = StepHeader(
            self,
            title="Configurar reglas de normalización",
            description="Selecciona las reglas que deseas aplicar a cada columna.",
        )
        header.pack(fill=tk.X, pady=(0, 10))

        controls = ttk.Frame(self)
        controls.pack(fill=tk.X, pady=(0, 10))

        apply_btn = PrimaryButton(
            controls,
            text="Aplicar normalización",
            command=self._apply_normalization,
        )
        apply_btn.pack(side=tk.LEFT)

        self.status_badge = StatusBadge(controls, text="Sin normalizar", status="warning")
        self.status_badge.pack(side=tk.LEFT, padx=(15, 0))

        content = ttk.Frame(self)
        content.pack(fill=tk.BOTH, expand=True)
        content.rowconfigure(0, weight=1)
        content.columnconfigure(0, weight=1)

        rules_card = InfoCard(content, title="Columnas y reglas")
        rules_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        container = ttk.Frame(rules_card.body())
        container.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(container, background=AppTheme.SURFACE, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.rules_frame = ttk.Frame(canvas, style="Card.TFrame")

        self.rules_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.create_window((0, 0), window=self.rules_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        preview_card = InfoCard(content, title="Vista previa")
        preview_card.grid(row=0, column=1, sticky="nsew")
        content.columnconfigure(1, weight=2)

        self.preview = DataTable(preview_card.body(), max_rows=50)
        self.preview.pack(fill=tk.BOTH, expand=True)

    def on_show(self) -> None:
        df = self.state.original_df
        if df is None:
            return

        self._render_column_rules(df.columns)
        self.preview.set_dataframe(df)
        self.status_badge.set_status(
            text=f"{len(df)} filas listas para configurar.",
            status="info",
        )

    def _render_column_rules(self, columns) -> None:
        for widget in self.rules_frame.winfo_children():
            widget.destroy()
        self._column_widgets = {}

        for col in columns:
            frame = ttk.LabelFrame(self.rules_frame, text=str(col), padding=8)
            frame.pack(fill=tk.X, pady=4, padx=2)

            checks = {}
            options = {}

            for rule in RuleType:
                row = ttk.Frame(frame)
                row.pack(fill=tk.X, pady=1)

                var = tk.BooleanVar(value=False)
                chk = ttk.Checkbutton(
                    row,
                    text=RULE_LABELS[rule],
                    variable=var,
                    command=lambda c=col, r=rule: self._on_rule_toggled(c, r),
                )
                chk.pack(side=tk.LEFT)

                tooltip = tk.Label(
                    row,
                    text="?",
                    background=AppTheme.SURFACE,
                    foreground=AppTheme.TEXT_MUTED,
                    font=(AppTheme.FONT_FAMILY, 8, "bold"),
                    cursor="question_arrow",
                )
                tooltip.pack(side=tk.LEFT, padx=(4, 0))
                self._bind_tooltip(tooltip, self.RULE_TOOLTIPS.get(rule, ""))

                checks[rule] = var

                if rule in self.RULES_WITH_OPTIONS:
                    option_frame = ttk.Frame(frame)
                    option_widgets = self._build_option_widgets(option_frame, rule)
                    option_frame.pack(anchor="w", padx=(20, 0), fill="x")
                    option_frame.pack_forget()
                    options[rule] = {
                        "frame": option_frame,
                        "widgets": option_widgets,
                    }

            self._column_widgets[col] = {
                "checks": checks,
                "options": options,
            }

    def _build_option_widgets(self, parent: ttk.Frame, rule: RuleType) -> dict:
        widgets: dict = {}

        if rule == RuleType.CHANGE_CASE:
            ttk.Label(parent, text="Formato:").pack(side=tk.LEFT)
            var = tk.StringVar(value=CaseOption.UPPER.value)
            combo = ttk.Combobox(
                parent,
                textvariable=var,
                values=[opt.value for opt in CaseOption],
                state="readonly",
                width=15,
            )
            combo.pack(side=tk.LEFT, padx=5)
            widgets["case_var"] = var

        elif rule == RuleType.FILL_EMPTY:
            ttk.Label(parent, text="Acción:").pack(side=tk.LEFT)
            action_var = tk.StringVar(value=EmptyHandling.KEEP.value)
            combo = ttk.Combobox(
                parent,
                textvariable=action_var,
                values=[opt.value for opt in EmptyHandling],
                state="readonly",
                width=15,
            )
            combo.pack(side=tk.LEFT, padx=5)
            ttk.Label(parent, text="Valor:").pack(side=tk.LEFT)
            fill_var = tk.StringVar(value="")
            entry = ttk.Entry(parent, textvariable=fill_var, width=15)
            entry.pack(side=tk.LEFT, padx=5)
            widgets["action_var"] = action_var
            widgets["fill_var"] = fill_var

        elif rule == RuleType.NORMALIZE_DATES:
            ttk.Label(parent, text="Formato (opcional):").pack(side=tk.LEFT)
            var = tk.StringVar(value="")
            entry = ttk.Entry(parent, textvariable=var, width=15)
            entry.pack(side=tk.LEFT, padx=5)
            widgets["format_var"] = var

        return widgets

    def _bind_tooltip(self, widget: tk.Widget, text: str) -> None:
        """Vincula un tooltip simple a un widget."""
        tooltip = None

        def show(event) -> None:
            nonlocal tooltip
            x = widget.winfo_rootx() + 20
            y = widget.winfo_rooty() + 20
            tooltip = tk.Toplevel(widget)
            tooltip.wm_overrideredirect(True)
            tooltip.wm_geometry(f"+{x}+{y}")
            label = tk.Label(
                tooltip,
                text=text,
                background=AppTheme.TEXT,
                foreground="white",
                font=(AppTheme.FONT_FAMILY, 9),
                wraplength=250,
                padx=8,
                pady=5,
            )
            label.pack()

        def hide(event) -> None:
            nonlocal tooltip
            if tooltip is not None:
                tooltip.destroy()
                tooltip = None

        widget.bind("<Enter>", show)
        widget.bind("<Leave>", hide)

    def _on_rule_toggled(self, column: str, rule: RuleType) -> None:
        widgets = self._column_widgets[column]
        is_checked = widgets["checks"][rule].get()

        if rule in self.RULES_WITH_OPTIONS:
            option_frame = widgets["options"][rule]["frame"]
            if is_checked:
                option_frame.pack(anchor="w", padx=(20, 0), fill="x")
            else:
                option_frame.pack_forget()

    def _apply_normalization(self) -> None:
        df = self.state.original_df
        if df is None:
            messagebox.showwarning("Sin datos", "No hay datos cargados.")
            return

        self.config(cursor="watch")
        self.status_badge.set_status("Aplicando normalización...", status="info")
        self.update_idletasks()

        column_rules = self._collect_rules()
        try:
            normalized = apply_rules(df, column_rules)
        except Exception as exc:
            self.config(cursor="")
            self.status_badge.set_status("Error al aplicar normalización", status="error")
            messagebox.showerror("Error", f"No se pudo aplicar la normalización:\n{exc}")
            return

        self.config(cursor="")
        self.state.column_rules = column_rules
        self.state.normalized_df = normalized
        self.preview.set_dataframe(normalized)
        self.status_badge.set_status(
            text=f"Normalización aplicada: {len(df)} → {len(normalized)} filas",
            status="success",
        )

    def _collect_rules(self) -> list:
        rules = []
        for col, widgets in self._column_widgets.items():
            col_rules = []
            for rule, var in widgets["checks"].items():
                if not var.get():
                    continue

                kwargs = {}
                if rule == RuleType.CHANGE_CASE:
                    case_value = widgets["options"][rule]["widgets"]["case_var"].get()
                    kwargs["case_option"] = CaseOption(case_value)
                elif rule == RuleType.FILL_EMPTY:
                    action_value = widgets["options"][rule]["widgets"]["action_var"].get()
                    kwargs["empty_handling"] = EmptyHandling(action_value)
                    kwargs["fill_value"] = widgets["options"][rule]["widgets"]["fill_var"].get()
                elif rule == RuleType.NORMALIZE_DATES:
                    fmt = widgets["options"][rule]["widgets"]["format_var"].get().strip()
                    if fmt:
                        kwargs["date_format"] = fmt

                col_rules.append(RuleConfig(rule, **kwargs))

            if col_rules:
                rules.append(ColumnRules(col, col_rules))

        return rules

    def can_proceed(self) -> bool:
        if self.state.normalized_df is not None:
            return True

        column_rules = self._collect_rules()
        if not column_rules:
            messagebox.showwarning(
                "Normalización requerida",
                "Debes seleccionar al menos una regla de normalización antes de continuar.",
            )
            return False

        self._apply_normalization()
        return self.state.normalized_df is not None
