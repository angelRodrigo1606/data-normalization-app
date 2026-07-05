"""Carga de archivos Excel en DataFrames."""

from pathlib import Path
from typing import List

import pandas as pd


def list_sheets(file_path: str) -> List[str]:
    """Devuelve los nombres de las hojas disponibles en un archivo Excel.

    Args:
        file_path: Ruta al archivo .xlsx.

    Returns:
        Lista de nombres de hojas.

    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueError: Si el archivo no es un Excel válido.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"El archivo no existe: {file_path}")

    try:
        excel_file = pd.ExcelFile(file_path, engine="openpyxl")
    except Exception as exc:
        raise ValueError(f"No se pudo leer el archivo Excel: {file_path}") from exc

    return excel_file.sheet_names


def load_sheet(file_path: str, sheet_name: str) -> pd.DataFrame:
    """Carga una hoja específica de un archivo Excel en un DataFrame.

    La primera fila se utiliza como encabezados de columnas.

    Args:
        file_path: Ruta al archivo .xlsx.
        sheet_name: Nombre de la hoja a cargar.

    Returns:
        DataFrame con los datos de la hoja seleccionada.

    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueNotFoundError: Si la hoja no existe en el archivo.
        ValueError: Si la hoja está vacía o no se puede leer.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"El archivo no existe: {file_path}")

    available_sheets = list_sheets(file_path)
    if sheet_name not in available_sheets:
        raise ValueError(
            f"La hoja '{sheet_name}' no existe. Hojas disponibles: {available_sheets}"
        )

    try:
        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name,
            engine="openpyxl",
            header=0,
        )
    except Exception as exc:
        raise ValueError(
            f"No se pudo cargar la hoja '{sheet_name}' del archivo: {file_path}"
        ) from exc

    if df.empty:
        raise ValueError(f"La hoja '{sheet_name}' no contiene datos.")

    return df
