
"""
CreditBridge authentication service.

Handles authentication of local development accounts.

University LDAP authentication will be implemented
separately when the university provides its configuration.
"""

from sqlalchemy import func

from app.models.user import User


def authenticate_local_user(email, password):
    """
    Authenticate a local CreditBridge development account.

    Returns:
        User: The authenticated user if credentials are valid.
        None: If authentication fails.
    """

    # Reject missing or invalid input.
    if not isinstance(email, str) or not isinstance(password, str):
        return None

    if not email.strip() or not password:
        return None

    # Normalize the email address.
    normalized_email = email.strip().lower()

    # Find the account without relying on email letter casing.
    user = User.query.filter(
        func.lower(User.email) == normalized_email
    ).first()

    # Reject unknown accounts.
    if user is None:
        return None

    # Reject disabled accounts.
    if not user.is_active:
        return None

    # Only local development accounts may use this method.
    # LDAP accounts must be authenticated by the university.
    if user.auth_provider != "local":
        return None

    # Verify the submitted password against the stored hash.
    if not user.check_password(password):
        return None

    # Authentication successful.
    return user
