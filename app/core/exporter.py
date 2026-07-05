"""Exportación de DataFrames normalizados a archivos Excel."""

from pathlib import Path
from typing import Optional

import pandas as pd


class OriginalFileOverwriteError(Exception):
    """Error lanzado cuando se intenta sobrescribir el archivo original."""

    pass


def export_dataframe(
    df: pd.DataFrame,
    output_path: str,
    original_path: Optional[str] = None,
    sheet_name: str = "Normalizado",
) -> str:
    """Exporta un DataFrame a un archivo Excel nuevo.

    Args:
        df: DataFrame con los datos normalizados.
        output_path: Ruta donde se guardará el archivo resultante.
        original_path: Ruta del archivo original, usada para evitar sobrescritura.
        sheet_name: Nombre de la hoja en el archivo exportado.

    Returns:
        Ruta absoluta del archivo exportado.

    Raises:
        OriginalFileOverwriteError: Si output_path coincide con original_path.
        ValueError: Si ocurre un error al escribir el archivo.
    """
    out_path = Path(output_path).resolve()

    if original_path and out_path == Path(original_path).resolve():
        raise OriginalFileOverwriteError(
            "No se puede sobrescribir el archivo original."
        )

    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_excel(out_path, sheet_name=sheet_name, index=False, engine="openpyxl")
    except Exception as exc:
        raise ValueError(f"No se pudo exportar el archivo: {output_path}") from exc

    return str(out_path)
