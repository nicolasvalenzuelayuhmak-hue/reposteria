from config import Config

def calcular_precio(torta: str, rellenos: list, decoracion: str, tamano: str = "") -> dict:
    desglose = {}
    tipo = Config.TIPOS_TORTA.get(torta, {}).get("tipo", "bizcochuelo")

    # Precio base según tipo de torta y tamaño
    if tipo == "bizcochuelo":
        precio_torta = Config.PRECIOS_BIZCOCHUELO.get(tamano, 0)
    elif torta == "Hojaldre":
        precio_torta = Config.PRECIOS_HOJALDRE.get(tamano, 0)
    elif torta == "Maria Luisa":
        precio_torta = Config.PRECIOS_MARIA_LUISA.get(tamano, 0)
    else:
        precio_torta = 0

    desglose[f"Torta ({tamano})"] = precio_torta

    # Rellenos extra
    extras = max(0, len(rellenos) - Config.RELLENOS_INCLUIDOS)
    if extras > 0:
        precio_rellenos = extras * Config.COSTO_RELLENO_EXTRA
        desglose[f"Rellenos extra (x{extras})"] = precio_rellenos
    else:
        precio_rellenos = 0
        desglose["Relleno incluido"] = 0

    # Decoración
    precio_deco = Config.PRECIO_DECORACION.get(decoracion, 0)
    if precio_deco > 0:
        desglose[f"Decoración ({decoracion})"] = precio_deco

    total = precio_torta + precio_rellenos + precio_deco
    return {"desglose": desglose, "total": total}
