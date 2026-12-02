
"""
CreditBridge route registration.

Registers all application Blueprints and the main home route.
"""

from flask import redirect, url_for

from app.routes.auth import auth_bp


def register_routes(app):
    """Register all CreditBridge routes."""

    # ---------------------------------------------------------
    # Authentication routes
    # ---------------------------------------------------------

    app.register_blueprint(auth_bp)

    # ---------------------------------------------------------
    # Main application route
    # ---------------------------------------------------------

    @app.route("/")
    def home():
        """Display the CreditBridge home page."""

        # Redirect authenticated users to the appropriate
        # dashboard in a later development stage.
        # For now, keep the existing welcome response.
        return "CreditBridge is running!"
