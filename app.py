from flask import Flask
from config import Config
from routes.pedidos import pedidos_bp
from routes.admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Filtro para formatear números con punto de miles: 4000 → 4.000
    @app.template_filter('format_miles')
    def format_miles(value):
        return f"${int(value):,}".replace(",", ".")

    app.register_blueprint(pedidos_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
