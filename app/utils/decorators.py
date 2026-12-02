
"""
CreditBridge access-control decorators.

Provides reusable decorators for protecting application routes
according to authentication status and user roles.
"""

from functools import wraps

from flask import abort
from flask_login import current_user, login_required


# =============================================================
# ROLE-BASED ACCESS CONTROL
# =============================================================

def roles_required(*allowed_roles):
    """
    Restrict access to users with one of the specified roles.

    Args:
        *allowed_roles: One or more permitted user roles.

    Example:
        @roles_required("admin")
        def admin_dashboard():
            ...

        @roles_required("lecturer", "admin")
        def lecturer_dashboard():
            ...

    Behaviour:
        - Unauthenticated users are redirected to login.
        - Authenticated users with an authorised role proceed.
        - Authenticated users without an authorised role
          receive HTTP 403 Forbidden.
    """

    # Ensure at least one role has been specified.
    if not allowed_roles:
        raise ValueError(
            "At least one permitted role must be specified."
        )

    # Create the route decorator.
    def decorator(view_function):

        @wraps(view_function)
        @login_required
        def wrapped_view(*args, **kwargs):

            # Read the authenticated user's role.
            user_role = current_user.role

            # Check whether the role is permitted.
            if user_role not in allowed_roles:

                # Reject access if the role is not permitted.
                abort(403)

            # Allow the original route to execute.
            return view_function(*args, **kwargs)

        return wrapped_view

    return decorator


# =============================================================
# INDIVIDUAL ROLE DECORATORS
# =============================================================

def student_required(view_function):
    """Allow access only to students."""

    return roles_required("student")(view_function)


def lecturer_required(view_function):
    """Allow access only to lecturers."""

    return roles_required("lecturer")(view_function)


def study_center_required(view_function):
    """Allow access only to study-centre staff."""

    return roles_required("study_center")(view_function)


def admin_required(view_function):
    """Allow access only to administrators."""

    return roles_required("admin")(view_function)
