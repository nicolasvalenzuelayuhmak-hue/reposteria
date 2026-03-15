import os

class Config:
    # ── Archivos ──────────────────────────────────────────
    BASE_DIR        = os.path.abspath(os.path.dirname(__file__))
    ARCHIVO_PEDIDOS = os.path.join(BASE_DIR, "pedidos.csv")

    # ── Seguridad ─────────────────────────────────────────
    SECRET_KEY = "cambia-esto-por-algo-secreto-123"

    # ── WhatsApp ──────────────────────────────────────────
    WHATSAPP_NUMERO = "5493815877497"  # ← cambiá esto por tu número
    EMAIL_REMITENTE = ""
    EMAIL_PASSWORD  = ""

    # ── Tipos de torta ────────────────────────────────────
    # tipo "bizcochuelo" → tamaños: 15, 20, 25-30, 40-50 personas
    # tipo "fria"        → tamaños: mediana (10-15) y grande (25-30)
    TIPOS_TORTA = {
        "Bizcochuelo Vainilla":   {"tipo": "bizcochuelo"},
        "Bizcochuelo Chocolate":  {"tipo": "bizcochuelo"},
        "Hojaldre":               {"tipo": "fria"},
        "Maria Luisa":            {"tipo": "fria"},
    }

    # ── Precios bizcochuelos (por tamaño) ─────────────────
    PRECIOS_BIZCOCHUELO = {
        "15 personas":    4000,
        "20 personas":    5000,
        "25-30 personas": 6500,
        "40-50 personas": 9000,
    }

    # ── Precios Hojaldre (por tamaño) ─────────────────────
    PRECIOS_HOJALDRE = {
        "Mediana (10-15 personas)": 3500,
        "Grande (25-30 personas)":  6000,
    }

    # ── Precios Maria Luisa (por tamaño) ──────────────────
    PRECIOS_MARIA_LUISA = {
        "Mediana (10-15 personas)": 3800,
        "Grande (25-30 personas)":  6500,
    }

    # ── Rellenos ──────────────────────────────────────────
    PRECIOS_RELLENOS = {
        "Dulce de leche": 0,
        "Chocolate":      500,
        "Frutos rojos":   800,
    }
    RELLENOS_INCLUIDOS  = 1
    COSTO_RELLENO_EXTRA = 500

    # ── Decoración ────────────────────────────────────────
    PRECIO_DECORACION = {
        "Crema":                  0,
        "Frutas frescas":       600,
        "Virutas de chocolate": 300,
    }

    # ── Turnos de retiro ──────────────────────────────────
    TURNOS = {
        "manana": "Mañana — antes de las 12:00 hs",
        "tarde":  "Tarde  — después de las 12:00 hs",
    }
