# Skill: Estilo de interfaz en Data Normalization App

Esta skill documenta cómo mantener y extender el sistema visual de la
aplicación de escritorio. Úsala cuando modifiques o agregues pantallas,
componentes o estilos en `app/ui/`.

## Stack

- Tkinter + ttk para la interfaz gráfica.
- El tema visual se centraliza en `app/ui/theme.py`.
- Los componentes reutilizables viven en `app/ui/widgets.py`.

## Aplicar el tema

Desde el punto de entrada (`app/main.py`) se aplica el tema una sola vez:

```python
from app.ui.theme import AppTheme

AppTheme.apply(root)
```

No configures `ttk.Style` directamente en otros archivos; si necesitas un
nuevo estilo, agrégalo en `AppTheme`.

## Paleta de colores

Los colores disponibles están en `AppTheme`:

- `BACKGROUND` — fondo de la ventana.
- `SURFACE` — fondo de tarjetas, tablas y paneles.
- `PRIMARY` — color principal (botones, encabezados de tabla).
- `PRIMARY_HOVER` — estado hover de botones principales.
- `PRIMARY_LIGHT` — selección suave.
- `TEXT` — texto principal.
- `TEXT_MUTED` — texto secundario.
- `BORDER` — bordes y separadores.
- `SUCCESS` / `SUCCESS_LIGHT` — estados de éxito.
- `WARNING` / `WARNING_LIGHT` — advertencias.
- `ERROR` / `ERROR_LIGHT` — errores.

Para widgets puros de Tkinter (`tk.Label`, `tk.Frame`, etc.) usa estos
colores directamente. Para widgets ttk usa los estilos definidos en el tema.

## Tipografía

Familias definidas en `AppTheme`:

- `FONT_FAMILY` — "Helvetica" (uso general).
- `FONT_MONO` — "Courier" (métricas, estadísticas).

Estilos de etiqueta ttk disponibles:

- `"Title.TLabel"` — título de la ventana.
- `"StepTitle.TLabel"` — título de un paso del wizard.
- `"Muted.TLabel"` — descripciones y texto secundario.
- `"Small.TLabel"` — notas pequeñas.
- `"Mono.TLabel"` — datos técnicos.
- `"Success.TLabel"`, `"Warning.TLabel"`, `"Error.TLabel"` — badges de estado.

## Componentes reutilizables

### InfoCard

Panel con fondo de superficie y padding uniforme.

```python
from app.ui.widgets import InfoCard

card = InfoCard(parent, title="Título opcional")
card.pack(fill=tk.BOTH, expand=True)

# El contenido va dentro de card.body().
ttk.Label(card.body(), text="Contenido").pack()
```

### PrimaryButton y SecondaryButton

Botones con estilo coherente:

```python
from app.ui.widgets import PrimaryButton, SecondaryButton

PrimaryButton(parent, text="Guardar", command=on_save)
SecondaryButton(parent, text="Cancelar", command=on_cancel)
```

### StatusBadge

Etiqueta coloreada según el estado:

```python
from app.ui.widgets import StatusBadge

badge = StatusBadge(parent, text="Listo", status="success")
badge.set_status("Error", status="error")
```

Estados soportados: `"info"`, `"success"`, `"warning"`, `"error"`.

### DataTable

Tabla para mostrar DataFrames con estilos aplicados:

```python
from app.ui.widgets import DataTable

table = DataTable(parent, max_rows=100)
table.pack(fill=tk.BOTH, expand=True)
table.set_dataframe(df)
```

### StepHeader

Encabezado con título, descripción y separador:

```python
from app.ui.widgets import StepHeader

StepHeader(
    parent,
    title="Título del paso",
    description="Breve explicación de qué hacer aquí.",
)
```

### WizardStepper

Indicador visual de progreso del wizard:

```python
from app.ui.widgets import WizardStepper

stepper = WizardStepper(parent, steps=["Cargar", "Reglas", "Resultado"])
stepper.set_current_index(1)
```

## Convenciones para nuevos pasos del wizard

1. Heredar de `WizardStep` (`app/ui/base.py`).
2. Implementar `on_show`, `on_leave` y `can_proceed` según sea necesario.
3. Usar `StepHeader` como encabezado.
4. Agrupar formularios y tablas dentro de `InfoCard`.
5. Usar `PrimaryButton` para la acción principal del paso.
6. Usar `StatusBadge` para mostrar estado de carga, éxito o error.
7. Mantener textos, docstrings y comentarios en español.

Ejemplo mínimo:

```python
import tkinter as tk

from app.ui.base import WizardStep
from app.ui.widgets import InfoCard, PrimaryButton, StepHeader


class ExampleStep(WizardStep):
    """Descripción del paso."""

    def __init__(self, parent: tk.Widget, state, controller) -> None:
        super().__init__(parent, state, controller)
        self._build_ui()

    def _build_ui(self) -> None:
        StepHeader(
            self,
            title="Título del paso",
            description="Explicación breve.",
        ).pack(fill=tk.X, pady=(0, 15))

        card = InfoCard(self, title="Sección")
        card.pack(fill=tk.BOTH, expand=True)

        PrimaryButton(card.body(), text="Acción", command=self._on_action).pack()

    def on_show(self) -> None:
        """Se ejecuta al mostrar el paso."""
        pass

    def can_proceed(self) -> bool:
        """Devuelve True si se puede avanzar."""
        return True
```

## Qué evitar

- No configurues `ttk.Style` en archivos individuales de pasos.
- No hardcodees colores o fuentes directamente en los pasos.
- No crees widgets propios de Tkinter sin usar los colores de `AppTheme`.
- No mezcles español e inglés en textos visibles para el usuario.

## Verificación

Antes de terminar un cambio de UI:

```bash
python -m pytest tests/ -v
python -m app.main
```
