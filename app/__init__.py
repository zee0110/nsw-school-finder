"""NSW School Finder — a Flask full-stack web application."""
__version__ = "1.0.0"

from flask import Flask


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config.from_mapping(SECRET_KEY="dev-key-change-in-prod")
    if test_config:
        app.config.update(test_config)

    from app import routes
    app.register_blueprint(routes.bp)

    return app
