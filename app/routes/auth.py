
"""
CreditBridge authentication routes.

Handles user login and logout.
"""

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import login_user, logout_user, current_user

from app.services.auth_service import authenticate_local_user


# Create the authentication Blueprint.
auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Display the login page and authenticate users."""

    # If the user is already logged in, redirect them.
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    # Handle submitted login credentials.
    if request.method == "POST":

        email = request.form.get("email", "")
        password = request.form.get("password", "")

        # Authenticate the local development account.
        user = authenticate_local_user(email, password)

        if user is not None:

            # Log the user into the current session.
            login_user(user)

            flash("Login successful.", "success")

            # Redirect to the originally requested page,
            # if one exists.
            next_page = request.args.get("next")

            # Avoid redirecting users to external websites.
            if next_page and next_page.startswith("/") and not next_page.startswith("//"):
                return redirect(next_page)

            return redirect(url_for("home"))

        # Do not reveal whether the email or password was wrong.
        flash("Invalid email address or password.", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    """Log out the currently authenticated user."""

    if current_user.is_authenticated:
        logout_user()
        flash("You have been logged out.", "info")

    return redirect(url_for("auth.login"))
