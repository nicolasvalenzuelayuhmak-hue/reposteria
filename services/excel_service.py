import pandas as pd
import os
from datetime import datetime

def guardar_pedido(datos: dict, archivo: str):
    """Guarda un pedido nuevo en el CSV. Crea el archivo si no existe."""

    datos["Fecha"] = datetime.now().strftime("%d/%m/%Y %H:%M")

    nuevo = pd.DataFrame([datos])

    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        try:
            pedidos = pd.read_csv(archivo)
            pedidos = pd.concat([pedidos, nuevo], ignore_index=True)
        except Exception:
            pedidos = nuevo
    else:
        pedidos = nuevo

    pedidos.to_csv(archivo, index=False)


def obtener_pedidos(archivo: str) -> list[dict]:
    """Devuelve todos los pedidos como lista de diccionarios."""
    if not os.path.exists(archivo) or os.path.getsize(archivo) == 0:
        return []
    try:
        df = pd.read_csv(archivo)
        return df.to_dict(orient="records")
    except Exception:
        return []
