from flask import Blueprint, render_template, request, current_app
from services.excel_service import guardar_pedido
from services.precio_service import calcular_precio
import urllib.parse

pedidos_bp = Blueprint("pedidos", __name__)

@pedidos_bp.route("/")
def index():
    from config import Config
    precios = {
        "bizcochuelo": Config.PRECIOS_BIZCOCHUELO,
        "hojaldre":    Config.PRECIOS_HOJALDRE,
        "maria_luisa": Config.PRECIOS_MARIA_LUISA,
    }
    return render_template("index.html", precios=precios)

@pedidos_bp.route("/pedido", methods=["POST"])
def pedido():
    nombre       = request.form.get("nombre", "").strip()
    torta        = request.form.get("torta", "")
    tamano       = request.form.get("tamano", "")
    rellenos     = request.form.getlist("relleno")
    decoracion   = request.form.get("decoracion", "")
    cobertura    = request.form.get("cobertura", "Merengue")
    fecha_retiro = request.form.get("fecha_retiro", "")
    turno        = request.form.get("turno", "")

    # Agregados opcionales (solo con 1 relleno)
    agregado_ddl       = request.form.get("agregado_ddl", "")
    agregado_chantilly = request.form.get("agregado_chantilly", "")
    agregado_pastelera = request.form.get("agregado_pastelera", "")

    agregados = []
    if agregado_ddl:       agregados.append(f"DDL: {agregado_ddl}")
    if agregado_chantilly: agregados.append(f"Chantilly: {agregado_chantilly}")
    if agregado_pastelera: agregados.append(f"Pastelera: {agregado_pastelera}")
    agregados_str = ", ".join(agregados) if agregados else "Sin agregados"

    precio_info = calcular_precio(torta, rellenos, decoracion, tamano)

    datos_pedido = {
        "Nombre":       nombre,
        "Torta":        torta,
        "Tamaño":       tamano if tamano else "—",
        "Relleno":      ", ".join(rellenos),
        "Agregados":    agregados_str,
        "Cobertura":    cobertura,
        "Decoracion":   decoracion,
        "Fecha retiro": fecha_retiro,
        "Turno":        turno,
        "Total":        precio_info["total"],
    }

    guardar_pedido(datos_pedido, current_app.config["ARCHIVO_PEDIDOS"])
    whatsapp_url = generar_link_whatsapp(datos_pedido)

    return render_template(
        "confirmacion.html",
        pedido=datos_pedido,
        desglose=precio_info["desglose"],
        total=precio_info["total"],
        whatsapp_url=whatsapp_url
    )


def generar_link_whatsapp(pedido: dict) -> str:
    numero = current_app.config.get("WHATSAPP_NUMERO", "")
    if not numero:
        return ""

    mensaje = (
        f"Nuevo pedido\n"
        f"Nombre: {pedido['Nombre']}\n"
        f"Torta: {pedido['Torta']}\n"
        f"Tamaño: {pedido['Tamaño']}\n"
        f"Relleno: {pedido['Relleno']}\n"
        f"Agregados: {pedido['Agregados']}\n"
        f"Cobertura: {pedido['Cobertura']}\n"
        f"Decoracion: {pedido['Decoracion']}\n"
        f"Fecha retiro: {pedido['Fecha retiro']}\n"
        f"Turno: {pedido['Turno']}\n"
        f"Total: ${pedido['Total']}"
    )

    texto = urllib.parse.quote(mensaje)
    user_agent = request.headers.get("User-Agent", "").lower()
    es_celular = any(x in user_agent for x in ["mobile", "android", "iphone"])

    if es_celular:
        return f"https://wa.me/{numero}?text={texto}"
    else:
        return f"https://web.whatsapp.com/send?phone={numero}&text={texto}"

    #return f"https://web.whatsapp.com/send?phone={numero}&text={urllib.parse.quote(mensaje)}"
