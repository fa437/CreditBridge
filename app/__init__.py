
import os

from flask import Flask

from app.extensions import db, migrate, login_manager, csrf


@login_manager.user_loader
def load_user(user_id):
    """
    Load a user from the database for Flask-Login.

    Flask-Login calls this function whenever it needs
    to restore a user's login session.
    """

    # Import the User model when needed.
    from app.models.user import User

    # Convert the stored user ID to an integer.
    # Return None if the ID is invalid.
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return None

    # Retrieve the user from the database.
    return db.session.get(User, user_id)


def create_app():
    """Create and configure the CreditBridge Flask application."""

    app = Flask(__name__, instance_relative_config=True)

    # Load application configuration.
    app.config.from_object("app.config.Config")
    app.config.from_prefixed_env()

    # Create the instance directory if it does not exist.
    os.makedirs(app.instance_path, exist_ok=True)

    # Initialise database extensions.
    db.init_app(app)

    # Import all database models.
    # This registers their tables with SQLAlchemy metadata.
    from app import models

    # Initialise Flask-Migrate.
    migrate.init_app(app, db)

    # Initialise authentication and CSRF protection.
    login_manager.init_app(app)
    csrf.init_app(app)

    # Configure Flask-Login.
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    # Register application routes.
    from app.routes import register_routes
    register_routes(app)

    return app
