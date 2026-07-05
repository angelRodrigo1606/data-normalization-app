## Alcance del Proyecto

### Objetivo

Desarrollar una aplicación de escritorio en **Python** que permita importar archivos de Excel, aplicar reglas de normalización sobre los datos y exportar un nuevo archivo limpio y consistente, sin modificar el archivo original.

### Alcance del MVP

La primera versión del proyecto estará enfocada en la normalización de datos contenidos en archivos **.xlsx** con estructura tabular (encabezados en la primera fila y registros organizados por filas).

El sistema permitirá:

* Importar archivos de Excel (.xlsx).
* Seleccionar la hoja de trabajo que se desea procesar.
* Visualizar los datos antes de realizar modificaciones.
* Configurar reglas de normalización para una o varias columnas.
* Aplicar procesos de limpieza de datos, entre ellos:

  * Eliminar espacios al inicio y al final del texto.
  * Reducir múltiples espacios consecutivos a uno solo.
  * Convertir texto a mayúsculas, minúsculas o formato de título.
  * Eliminar caracteres especiales o saltos de línea.
  * Normalizar formatos de fechas.
  * Convertir valores numéricos almacenados como texto.
  * Detectar y eliminar registros duplicados.
  * Gestionar valores vacíos mediante reglas básicas.
* Mostrar una vista previa de los cambios antes de exportar.
* Generar un nuevo archivo Excel con la información normalizada, preservando el archivo original.

### Flujo funcional del sistema

El funcionamiento general del sistema seguirá el siguiente flujo:

```text
Cargar archivo Excel
        ↓
Seleccionar hoja de trabajo
        ↓
Visualizar datos
        ↓
Configurar reglas de normalización
        ↓
Aplicar normalización
        ↓
Previsualizar resultados
        ↓
Exportar nuevo archivo Excel
```

### Restricciones del MVP

Para mantener un alcance controlado y facilitar una implementación incremental, la primera versión **no incluirá**:

* Soporte para archivos `.xls` o `.csv`.
* Procesamiento simultáneo de múltiples archivos.
* Automatización mediante carpetas monitoreadas.
* Integración con bases de datos.
* Sincronización con servicios en la nube.
* Macros o compatibilidad con VBA.
* Reglas de normalización personalizadas mediante scripting.
* Inteligencia artificial para corrección automática de datos.
* Trabajo colaborativo o múltiples usuarios.
* Edición directa del archivo original.

### Supuestos

El sistema asumirá que:

* Los datos se encuentran organizados en formato tabular.
* La primera fila contiene los nombres de las columnas.
* Cada columna representa un único tipo de información (por ejemplo, nombres, fechas o teléfonos).
* El usuario seleccionará manualmente las reglas de normalización que desea aplicar.

### Fuera del alcance

No forma parte de este proyecto la validación de reglas de negocio específicas (por ejemplo, validar RUC, DNI, correos electrónicos o teléfonos de un país determinado), ni la limpieza inteligente basada en aprendizaje automático. Estas funcionalidades podrán incorporarse en versiones posteriores mediante módulos adicionales.
