# Guía para Agentes de Código — Data Normalization App

Este documento resume la arquitectura, convenciones y comandos clave del proyecto para quienes escriban o modifiquen código con asistencia de IA. El proyecto utiliza español en docstrings, comentarios, README y documentación de alcance; mantén ese idioma en cualquier cambio que hagas.

## Visión general del proyecto

**Data Normalization App** es una aplicación de escritorio en Python para importar archivos Excel (`.xlsx`), aplicar reglas de normalización por columna y exportar un nuevo archivo limpio sin modificar el original.

- **Estado actual:** MVP funcional.
- **Formato soportado:** archivos `.xlsx` con estructura tabular (primera fila como encabezados).
- **Flujo de trabajo:** Cargar archivo → Vista previa → Configurar reglas → Resultado/exportación.
- **Autor:** Ngel.
- **Versión:** `0.1.0` (definida en `app/__init__.py`).

### Alcance del MVP

Incluye:

- Carga de archivos `.xlsx` y selección de hoja.
- Vista previa de datos originales y normalizados.
- Reglas de normalización por columna: trim, colapsar espacios, cambio de mayúsculas/minúsculas, eliminar caracteres especiales, normalizar fechas, convertir texto a número, eliminar duplicados y gestionar vacíos.
- Exportación a un archivo `.xlsx` nuevo.

No incluye (y no se debe asumir):

- Soporte para `.xls`, `.csv` u otros formatos.
- Procesamiento por lotes, carpetas monitoreadas, bases de datos o servicios en la nube.
- Reglas personalizadas mediante scripting o inteligencia artificial.
- Edición directa del archivo original.

## Stack tecnológico

| Componente | Herramienta | Notas |
|------------|-------------|-------|
| Lenguaje | Python 3.13 | Entorno virtual ya configurado en `venv/`. |
| GUI | Tkinter + ttk | Incluido en la stdlib; tema `"clam"`. |
| Lectura/escritura Excel | openpyxl | Motor subyacente para pandas. |
| Manipulación de datos | pandas | Limpieza, transformación y detección de duplicados. |
| Pruebas | pytest | Configuración mínima, sin archivos adicionales de configuración. |

No existe `pyproject.toml`, `setup.py`, `setup.cfg`, `tox.ini`, `Makefile` ni configuración de CI/CD. El proyecto se maneja únicamente con `requirements.txt`.

## Estructura del proyecto

```text
data-normalization-app/
├── app/
│   ├── __init__.py              # Versión y autor
│   ├── main.py                  # Punto de entrada; inicia Tkinter
│   ├── core/                    # Lógica de negocio (independiente de la UI)
│   │   ├── loader.py            # Carga de archivos y hojas Excel
│   │   ├── exporter.py          # Exportación de DataFrames a .xlsx
│   │   ├── normalizer.py        # Motor de reglas de normalización
│   │   └── rules.py             # Tipos, enums y configuración de reglas
│   └── ui/                      # Interfaz gráfica
│       ├── app.py               # Ventana principal y wizard
│       ├── base.py              # AppState y WizardStep
│       ├── widgets.py           # DataTable y StepHeader reutilizables
│       ├── file_step.py         # Paso 1: carga de archivo
│       ├── preview_step.py      # Paso 2: vista previa
│       ├── rules_step.py        # Paso 3: reglas y aplicación
│       └── result_step.py       # Paso 4: resultado y exportación
├── tests/
│   ├── fixtures/sample.xlsx     # Archivo de prueba
│   ├── test_loader.py
│   ├── test_normalizer.py
│   ├── test_exporter.py
│   └── test_integration.py
├── requirements.txt
├── README.md
├── alcance-del-proyecto.md
├── plan-mvp.md
└── venv/
```

## Entorno y dependencias

El entorno virtual ya existe en `venv/` y usa Python 3.13. Para activarlo e instalar dependencias:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

Contenido actual de `requirements.txt`:

```text
pandas>=2.0.0
openpyxl>=3.1.0
pytest>=8.0.0
```

## Ejecutar la aplicación

Desde la raíz del proyecto, con el entorno virtual activo:

```bash
python -m app.main
```

No uses `python app/main.py` directamente, porque los imports absolutos (`from app.core...`, `from app.ui...`) requieren que el paquete `app` esté disponible desde la raíz.

## Pruebas

Ejecutar todas las pruebas:

```bash
python -m pytest tests/ -v
```

El proyecto no usa configuración adicional de pytest. Las pruebas actuales cubren:

- Carga y listado de hojas Excel (`test_loader.py`).
- Motor de normalización regla por regla (`test_normalizer.py`).
- Exportación y protección contra sobrescritura (`test_exporter.py`).
- Flujo completo de carga → normalización → exportación (`test_integration.py`).

Al agregar una nueva regla, agrega tests en `tests/test_normalizer.py` y, de ser posible, un caso de integración en `tests/test_integration.py`.

## Convenciones de código

- **Idioma:** escribe docstrings, comentarios, mensajes de error y documentación en **español**, coherente con el resto del proyecto.
- **Formato:** el proyecto no aplica black, ruff, flake8 ni formateadores automáticos. Mantén el estilo existente: comillas dobles, sangría de 4 espacios, líneas razonablemente cortas.
- **Tipado:** usa anotaciones de tipo de Python (`typing`) donde sea útil. Los módulos de `core` y `ui` ya las usan ampliamente.
- **Imports:**
  - En `app/core` se prefieren imports absolutos o relativos mínimos.
  - En `app/ui` los imports son absolutos desde `app.core...` y `app.ui...`.
  - Evita imports circulares; `normalizer.py` hace un import local de `ColumnRules` dentro de `apply_rules` para evitar uno.
- **Docstrings:** todos los módulos, clases y funciones públicas deben tener docstring descriptivo.

## Arquitectura y decisiones importantes

### Separación entre `core` y `ui`

La lógica de negocio vive en `app/core` y no debe depender de Tkinter. La interfaz en `app/ui` consume `app/core` y mantiene el estado compartido en `AppState` (`app/ui/base.py`). Esto permite, en el futuro, reemplazar Tkinter por otra GUI o una CLI sin tocar `core`.

### Estado compartido (`AppState`)

- `current_file_path`: ruta del archivo original.
- `current_sheet`: hoja seleccionada.
- `original_df`: DataFrame cargado desde Excel.
- `normalized_df`: DataFrame después de aplicar reglas.
- `column_rules`: lista de `ColumnRules` configuradas por el usuario.

### Wizard de pasos

`NormalizerApp` (`app/ui/app.py`) administra cuatro pasos: `FileStep`, `PreviewStep`, `RulesStep` y `ResultStep`. Cada paso hereda de `WizardStep` e implementa `on_show`, `on_leave` y `can_proceed` según necesite.

### Motor de normalización

- Las reglas se definen en `app/core/rules.py` como enums (`RuleType`, `CaseOption`, `EmptyHandling`) y dataclasses (`RuleConfig`, `ColumnRules`).
- Las transformaciones están en `app/core/normalizer.py` como funciones privadas (`_apply_*`).
- `apply_rules(df, column_rules)` recorre las reglas por columna y devuelve un nuevo DataFrame.
- `DROP_DUPLICATES` se acumula y se aplica una sola vez al final sobre todas las columnas que lo solicitaron.
- `FILL_EMPTY` con `DROP_ROW` puede reducir el número de filas; el resto de reglas preserva la cantidad de filas.

## Cómo agregar una nueva regla de normalización

1. Agrega el nuevo tipo en `RuleType` dentro de `app/core/rules.py`.
2. Si requiere opciones, define los enums/dataclass necesarios y los labels en `RULE_LABELS`, `CASE_LABELS` o `EMPTY_LABELS` según corresponda.
3. Implementa la función de transformación en `app/core/normalizer.py` y conéctala en `apply_rules`.
4. Si la regla tiene opciones, agrégala al conjunto `RULES_WITH_OPTIONS` en `app/ui/rules_step.py` e implementa sus widgets en `_build_option_widgets`.
5. Actualiza la UI en `app/ui/rules_step.py` para mostrar la regla.
6. Agrega tests en `tests/test_normalizer.py`.

## Consideraciones de seguridad y robustez

- **No sobrescribir el original:** `export_dataframe` compara rutas absolutas y lanza `OriginalFileOverwriteError` si el destino coincide con el archivo de origen. La UI muestra un mensaje de error claro.
- **Manejo de errores en la UI:** los pasos capturan excepciones y muestran `messagebox.showerror` o `showwarning` para no romper la aplicación.
- **Datos de entrada:** se asume que la primera fila contiene encabezados y que cada columna representa un tipo de información coherente. No se realizan validaciones de negocio (RUC, DNI, correos, teléfonos, etc.).
- **Entorno virtual:** no modifiques el sistema global de Python; todo debe instalarse dentro de `venv/`.
- **No ejecutes código que modifique archivos fuera del directorio del proyecto** salvo que la funcionalidad lo exija explícitamente (por ejemplo, diálogos de guardar archivo iniciados por el usuario).

## Limitaciones conocidas

- Solo `.xlsx`; `.xls` y `.csv` no están soportados.
- Procesa un archivo a la vez.
- No hay automatización por carpetas, integración con bases de datos ni servicios en la nube.
- No permite reglas personalizadas mediante scripting ni IA.
- La UI no muestra más de 100 filas en las tablas de vista previa (configurable en `DataTable.max_rows`).

## Referencias rápidas

- `README.md`: guía de usuario, instalación y características.
- `alcance-del-proyecto.md`: alcance, restricciones y supuestos del MVP.
- `plan-mvp.md`: plan de implementación por fases y criterios de aceptación.
