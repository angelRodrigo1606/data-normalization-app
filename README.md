# Data Normalization App

Aplicación de escritorio en Python para importar archivos Excel, aplicar reglas de normalización sobre los datos y exportar un nuevo archivo limpio y consistente, sin modificar el archivo original.

> **Estado:** MVP funcional. Soporta archivos `.xlsx` con estructura tabular (encabezados en la primera fila).

## Características

- Carga de archivos Excel `.xlsx`.
- Selección de la hoja de trabajo a procesar.
- Vista previa de los datos originales.
- Configuración de reglas de normalización por columna:
  - Eliminar espacios al inicio y final.
  - Reducir múltiples espacios consecutivos.
  - Convertir texto a mayúsculas, minúsculas o formato título.
  - Eliminar caracteres especiales y saltos de línea.
  - Normalizar formatos de fechas.
  - Convertir valores numéricos almacenados como texto.
  - Detectar y eliminar registros duplicados.
  - Gestionar valores vacíos (dejar, rellenar o eliminar fila).
- Vista previa del resultado antes de exportar.
- Exportación a un nuevo archivo `.xlsx`, preservando el original.

## Requisitos

- Python 3.10 o superior.
- Dependencias listadas en `requirements.txt`.

## Instalación

1. Clonar o descargar el proyecto.
2. Crear y activar un entorno virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Uso

Ejecutar la aplicación desde la raíz del proyecto:

```bash
python -m app.main
```

### Flujo de trabajo

1. **Cargar archivo:** selecciona un archivo `.xlsx` y la hoja que deseas procesar.
2. **Vista previa:** revisa los datos tal como fueron cargados.
3. **Configurar reglas:** activa las reglas que deseas aplicar a cada columna y presiona **Aplicar normalización**.
4. **Resultado:** revisa los datos limpios y exporta un nuevo archivo Excel.

## Ejecución de pruebas

El proyecto incluye pruebas unitarias e de integración. Para ejecutarlas:

```bash
python -m pytest tests/ -v
```

## Estructura del proyecto

```
data-normalization-app/
├── app/
│   ├── main.py              # Punto de entrada
│   ├── core/                # Lógica de negocio
│   │   ├── loader.py        # Carga de archivos Excel
│   │   ├── exporter.py      # Exportación de resultados
│   │   ├── normalizer.py    # Motor de normalización
│   │   └── rules.py         # Tipos y configuración de reglas
│   └── ui/                  # Interfaz gráfica
│       ├── app.py           # Ventana principal
│       ├── base.py          # Estado y clase base del wizard
│       ├── widgets.py       # Widgets reutilizables
│       ├── file_step.py     # Paso 1: carga de archivo
│       ├── preview_step.py  # Paso 2: vista previa
│       ├── rules_step.py    # Paso 3: configurar reglas
│       └── result_step.py   # Paso 4: exportar resultado
├── tests/                   # Pruebas
├── requirements.txt         # Dependencias
├── plan-mvp.md              # Plan de implementación
└── README.md                # Este archivo
```

## Cómo agregar nuevas reglas

Para extender el motor de normalización:

1. Agregar el nuevo tipo en `app/core/rules.py` (`RuleType`).
2. Implementar la función de transformación en `app/core/normalizer.py`.
3. Conectar la regla en `apply_rules`.
4. Actualizar `RULE_LABELS` y la interfaz en `app/ui/rules_step.py` si debe ser configurable por el usuario.
5. Agregar tests en `tests/test_normalizer.py`.

## Limitaciones del MVP

- Solo soporta archivos `.xlsx`.
- Procesa un archivo a la vez.
- No incluye automatización por carpetas, integración con bases de datos ni servicios en la nube.
- No permite reglas personalizadas mediante scripting ni inteligencia artificial.
- No edita el archivo original.

## Autor

Creador: Ngel
