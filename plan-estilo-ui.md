# Plan de mejora de estilo de la interfaz

**Estado:** propuesto  
**Versión objetivo:** 0.2.0  
**Fecha:** 2026-07-05

## Resumen

Mejorar la apariencia y la experiencia de uso de la aplicación de escritorio manteniendo el stack actual (Tkinter + ttk). Las mejoras se harán de forma progresiva, de menor a mayor invasividad, para poder detenerse en cualquier punto funcional.

## Objetivos

1. Centralizar el tema visual para que todos los pasos se vean coherentes.
2. Mejorar la legibilidad de tablas, formularios y encabezados.
3. Reducir la sensación de "interfaz por defecto" sin agregar dependencias pesadas.
4. Dejar documentado el sistema visual para futuras modificaciones.

## Fases

### Fase 1: Tema visual centralizado

Crear `app/ui/theme.py` que configure `ttk.Style` de forma unificada y reemplazar la configuración mínima que hoy existe en `app/main.py`.

Contenido de `theme.py`:

- **Paleta de colores:**
  - `BACKGROUND`: color de fondo de la ventana.
  - `SURFACE`: fondo de tarjetas y paneles.
  - `PRIMARY`: color principal para botones y acentos.
  - `PRIMARY_HOVER`: variante más oscura para el estado hover.
  - `TEXT`: color principal de texto.
  - `TEXT_MUTED`: texto secundario.
  - `BORDER`: bordes suaves.
  - `SUCCESS`, `WARNING`, `ERROR`: estados informativos.

- **Tipografía:**
  - `FONT_TITLE`: título de la ventana (Helvetica, 16, bold).
  - `FONT_STEP_TITLE`: título de paso (Helvetica, 14, bold).
  - `FONT_BODY`: texto general (Helvetica, 10).
  - `FONT_SMALL`: etiquetas secundarias (Helvetica, 9).
  - `FONT_MONO`: valores técnicos o estadísticas (monospace).

- **Espaciado:**
  - `PADDING_XS`, `PADDING_SM`, `PADDING_MD`, `PADDING_LG`.

- **Estilos ttk personalizados:**
  - `Title.TLabel`
  - `Subtitle.TLabel`
  - `Muted.TLabel`
  - `Primary.TButton`
  - `Secondary.TButton`
  - `Card.TFrame`
  - `CardTitle.TLabel`

Archivos afectados:

- `app/ui/theme.py` (nuevo)
- `app/main.py`

### Fase 2: Stepper visual

Reemplazar el indicador de paso textual actual por un stepper con cuatro burbujas unidas por una línea.

Requisitos:

- El paso actual debe resaltarse con el color primario.
- Los pasos completados deben tener un color distintivo.
- Los pasos futuros deben verse deshabilitados.
- Debe actualizarse automáticamente al navegar entre pasos.

Implementación:

- Nuevo componente `WizardStepper` en `app/ui/widgets.py`.
- Integrar en `NormalizerApp._build_header` dentro de `app/ui/app.py`.

Archivos afectados:

- `app/ui/widgets.py`
- `app/ui/app.py`

### Fase 3: Componentes reutilizables mejorados

Mejorar los widgets compartidos para que la app completa se beneficie automáticamente.

#### `DataTable`

- Fila alternada con fondo suave (`striped`).
- Encabezados con fondo del color primario y texto claro.
- Bordes de celda sutiles.
- Ajuste inicial del ancho de columnas al contenido.
- Padding interno y márgenes consistentes.

#### `StepHeader`

- Añadir una línea divisoria debajo del título.
- Separar visualmente título y descripción.
- Usar los estilos del tema centralizado.

#### Nuevos componentes

- `PrimaryButton`: wrapper de `ttk.Button` con estilo principal.
- `SecondaryButton`: wrapper con estilo secundario.
- `InfoCard`: panel con borde, fondo de superficie y padding uniforme.
- `StatusBadge`: etiqueta coloreada según el estado (info, success, warning).

Archivos afectados:

- `app/ui/widgets.py`
- Posibles ajustes en todos los pasos del wizard para usar los nuevos componentes.

### Fase 4: Rediseño de cada paso del wizard

Aplicar el tema y los nuevos componentes a cada paso.

#### `FileStep`

- Agrupar el formulario dentro de un `InfoCard`.
- Destacar el botón de seleccionar archivo como acción principal (`PrimaryButton`).
- Mostrar la información de carga en un `StatusBadge`.

#### `PreviewStep`

- Rodear la tabla con un `InfoCard`.
- Mejorar el mensaje de estado con la fuente monospace y el color muted.

#### `RulesStep`

- Convertir cada columna en un `InfoCard` colapsable.
- Mostrar las opciones de una regla solo cuando esté activa.
- Añadir tooltips breves a cada regla.
- Separar claramente la sección de configuración de la vista previa.

#### `ResultStep`

- Resaltar las métricas (filas originales/resultantes) en un `InfoCard`.
- Hacer que el botón de exportar sea la acción principal.
- Mostrar confirmación de exportación con `StatusBadge` de éxito.

Archivos afectados:

- `app/ui/file_step.py`
- `app/ui/preview_step.py`
- `app/ui/rules_step.py`
- `app/ui/result_step.py`

### Fase 5: Feedback visual y micro-interacciones

- Cursor de espera (`watch`) mientras se aplica la normalización.
- Mensaje transitorio "Aplicando normalización..." en el estado.
- Estados deshabilitados más claros para botones.
- Tooltips informativos en las reglas del paso 3.

Archivos afectados:

- `app/ui/rules_step.py`
- `app/ui/app.py`

### Fase 6: Skill del proyecto para UI

Crear una skill propia del proyecto que documente el sistema visual y facilite mantener la coherencia en futuros cambios.

Ruta: `.skills/ui-style/SKILL.md`

Contenido sugerido:

- Cómo importar y aplicar el tema desde `app/ui/theme.py`.
- Paleta de colores y tipografía disponibles.
- Cuándo usar `PrimaryButton`, `SecondaryButton`, `InfoCard` y `StatusBadge`.
- Convención para agregar nuevos pasos al wizard.
- Ejemplo mínimo de un paso nuevo usando los componentes base.

Archivos afectados:

- `.skills/ui-style/SKILL.md` (nuevo)

## Criterios de aceptación

1. El tema visual se configura desde un solo archivo.
2. Todos los pasos del wizard usan los mismos colores, tipografías y espaciados.
3. La tabla de datos tiene encabezados estilizados y filas alternadas.
4. El stepper muestra claramente en qué paso se encuentra el usuario.
5. Los tests existentes siguen pasando (`python -m pytest tests/ -v`).
6. La aplicación se ejecuta sin errores visuales (`python -m app.main`).

## Orden recomendado de implementación

1. Fase 1 (tema centralizado)
2. Fase 3 (`DataTable`, `StepHeader` y componentes base)
3. Fase 2 (stepper visual)
4. Fase 4 (rediseño de pasos)
5. Fase 5 (feedback visual)
6. Fase 6 (skill del proyecto)

## Notas

- No se agregarán nuevas dependencias; todo se hará con Tkinter/ttk.
- Se mantendrá el español en docstrings, comentarios y mensajes de UI.
- Los cambios deben ser reversibles fácilmente si alguno no convence.
