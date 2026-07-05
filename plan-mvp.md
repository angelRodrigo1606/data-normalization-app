# Plan de implementación — MVP Data Normalization App

## 1. Resumen

Construir una aplicación de escritorio en Python que permita cargar un archivo `.xlsx`, seleccionar una hoja, configurar reglas de normalización por columna, previsualizar el resultado y exportar un nuevo archivo Excel sin modificar el original. El enfoque es mantener el MVP simple, modular y fácil de extender en versiones futuras.

## 2. Stack tecnológico recomendado

| Componente | Herramienta | Justificación |
|------------|-------------|---------------|
| Lenguaje | Python 3.13 | Ya configurado en el entorno virtual del proyecto. |
| GUI | Tkinter (stdlib) + ttk | Incluido con Python, suficiente para un MVP con tablas y formularios simples; evita dependencias pesadas. |
| Lectura/escritura Excel | openpyxl | Librería nativa para `.xlsx`, no requiere runtime externo. |
| Manipulación de datos | pandas | Facilita la limpieza, transformación y detección de duplicados; openpyxl actúa como motor de escritura. |
| Empaquetado (opcional) | PyInstaller | Para generar un ejecutable de escritorio al finalizar el MVP. |

## 3. Estructura de archivos propuesta

```
data-normalization-app/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Punto de entrada
│   ├── core/
│   │   ├── __init__.py
│   │   ├── loader.py           # Carga de archivos y hojas Excel
│   │   ├── exporter.py         # Exportación del resultado
│   │   ├── normalizer.py       # Motor de reglas de normalización
│   │   └── rules.py            # Definición de reglas disponibles
│   └── ui/
│       ├── __init__.py
│       ├── app.py              # Ventana principal y navegación de pasos
│       ├── file_step.py        # Paso 1: carga de archivo y selección de hoja
│       ├── preview_step.py     # Paso 2: vista previa de datos crudos
│       ├── rules_step.py       # Paso 3: configuración de reglas por columna
│       ├── result_step.py      # Paso 4: previsualización y exportación
│       └── widgets.py          # Utilidades de UI reutilizables
├── tests/
│   ├── __init__.py
│   ├── test_loader.py
│   ├── test_normalizer.py
│   └── fixtures/
│       └── sample.xlsx
├── requirements.txt
├── README.md
└── venv/
```

## 4. Fases de implementación

### Fase 1: Setup y estructura base
- Activar el entorno virtual existente.
- Definir `requirements.txt` con: `pandas`, `openpyxl`.
- Crear la estructura de carpetas `app/`, `app/core/`, `app/ui/`, `tests/`.
- Configurar un script de entrada `app/main.py` que inicie la aplicación Tkinter.
- Definir constantes y tipos básicos en `app/core/rules.py`.

### Fase 2: Core — carga y exportación de Excel
- Implementar `loader.py`:
  - Abrir diálogo de selección de archivo.
  - Leer nombres de hojas disponibles.
  - Cargar la hoja seleccionada en un `pandas.DataFrame` (primera fila como encabezados).
- Implementar `exporter.py`:
  - Guardar el `DataFrame` resultante en un archivo `.xlsx` nuevo.
  - No sobrescribir el archivo original.
- Agregar tests unitarios para carga y exportación.

### Fase 3: Core — motor de normalización
- Implementar `normalizer.py` con funciones independientes para cada regla:
  - `trim`: eliminar espacios al inicio/final.
  - `collapse_spaces`: reducir múltiples espacios a uno.
  - `change_case`: mayúsculas, minúsculas, título.
  - `remove_special_chars`: eliminar caracteres especiales y saltos de línea.
  - `normalize_dates`: convertir a fecha estándar (`YYYY-MM-DD`).
  - `convert_text_to_number`: valores numéricos almacenados como texto.
  - `drop_duplicates`: eliminar filas duplicadas.
  - `fill_empty`: reglas básicas para vacíos (dejar, rellenar con valor fijo, eliminar fila).
- Diseñar un registro de reglas que asocie una columna con una lista de transformaciones.
- Implementar `apply_rules(df, rules) -> df`.
- Agregar tests unitarios con casos de borde.

### Fase 4: UI — flujo principal
- Implementar `app.py` con un contenedor de pasos (wizard) usando `ttk.Notebook` o frames navegables.
- **Paso 1 — Carga (`file_step.py`)**:
  - Botón "Seleccionar archivo".
  - Combobox para elegir hoja.
  - Mostrar nombre del archivo y cantidad de filas/columnas.
- **Paso 2 — Vista previa (`preview_step.py`)**:
  - Tabla con los datos cargados (usar `Treeview` con scroll).
- **Paso 3 — Reglas (`rules_step.py`)**:
  - Lista de columnas detectadas.
  - Por cada columna, seleccionar tipo de dato y reglas a aplicar (checkboxes o lista).
  - Validar que no se combinen reglas incompatibles.
- **Paso 4 — Resultado (`result_step.py`)**:
  - Tabla con vista previa de los datos normalizados.
  - Botón "Exportar" para guardar el nuevo archivo.
  - Indicador de cambios aplicados (resumen).

### Fase 5: Integración y pruebas
- Conectar los pasos de la UI con las funciones de `core`.
- Validar el flujo completo con archivos de prueba.
- Manejar errores comunes: archivo bloqueado, hoja vacía, formato inesperado, columnas sin tipo.
- Ejecutar pruebas unitarias y ajustar.

### Fase 6: Documentación y entrega
- Actualizar `README.md` con instrucciones de instalación, uso y ejemplos.
- Documentar cómo agregar nuevas reglas en versiones futuras.
- (Opcional) Generar ejecutable con PyInstaller.

## 5. Criterios de aceptación del MVP

- [ ] Se puede cargar un archivo `.xlsx` y seleccionar cualquier hoja disponible.
- [ ] Se visualizan los datos originales en una tabla.
- [ ] Se configuran reglas de normalización por columna.
- [ ] Se aplica la normalización sin modificar el archivo original.
- [ ] Se previsualiza el resultado antes de exportar.
- [ ] Se exporta un nuevo archivo `.xlsx` con los datos limpios.
- [ ] Las funciones principales tienen cobertura de pruebas unitarias.
- [ ] El README explica cómo instalar y ejecutar la aplicación.

## 6. Riesgos y mitigaciones

| Riesgo | Mitigación |
|--------|------------|
| Rendimiento con archivos grandes | Usar pandas para vectorizar operaciones; en la UI mostrar solo una muestra si el dataset es muy grande. |
| Formato de fechas ambiguo | Permitir al usuario seleccionar el formato de origen; por defecto usar inferencia de pandas con `dayfirst=False`. |
| Dependencia de openpyxl para tipos específicos | Documentar limitaciones; para el MVP solo se soporta `.xlsx`. |
| UI poco escalable en Tkinter | Mantener la lógica de negocio desacoplada para poder cambiar de GUI en el futuro. |

## 7. Próximos pasos sugeridos

1. Aprobar el stack y la estructura de archivos.
2. Implementar la Fase 1 y Fase 2 (carga/exportación).
3. Iterar sobre el motor de normalización.
4. Construir la UI paso a paso.
