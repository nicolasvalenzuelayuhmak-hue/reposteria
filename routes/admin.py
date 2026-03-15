from flask import Blueprint, render_template, current_app
from services.excel_service import obtener_pedidos

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/")
def panel():
    """Panel de administración — muestra todos los pedidos."""
    pedidos = obtener_pedidos(current_app.config["ARCHIVO_PEDIDOS"])
    total_recaudado = sum(p.get("Total", 0) for p in pedidos if p.get("Total"))
    return render_template(
        "admin/panel.html",
        pedidos=pedidos,
        total_recaudado=total_recaudado
    )

# TODO: agregar login antes de exponer esto en producción
# @admin_bp.before_request
# def require_login():
#     if not session.get("admin"):
#         return redirect(url_for("admin.login"))
