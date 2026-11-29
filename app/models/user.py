
from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app.extensions import db


class User(UserMixin, db.Model):
    """Represents a CreditBridge user."""

    __tablename__ = "users"

    # Primary key: unique identifier for every user.
    id = db.Column(db.Integer, primary_key=True)

    # University account information.
    email = db.Column(
        db.String(255),
        unique=True,
        nullable=False,
        index=True
    )

    full_name = db.Column(db.String(150), nullable=False)

    # CreditBridge permissions.
    role = db.Column(db.String(20), nullable=False)

    # Authentication provider: local or ldap.
    auth_provider = db.Column(
        db.String(20),
        nullable=False,
        default="local"
    )

    # Used only for local development accounts.
    password_hash = db.Column(db.String(256), nullable=True)

    # Student-specific information.
    matriculation_number = db.Column(
        db.String(50),
        unique=True,
        nullable=True
    )

    program = db.Column(db.String(150), nullable=True)

    # Account status.
    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    # Account creation timestamp.
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    
    def set_password(self, password):
        """Hash a password for a local development account."""

        # SQLAlchemy column defaults may not be applied until insertion.
        # Treat an unset provider as a local development account.
        if self.auth_provider is None:
            self.auth_provider = "local"

        # LDAP accounts must never receive locally stored passwords.
        if self.auth_provider != "local":
            raise ValueError(
                "Passwords can only be set for local accounts."
            )

        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify a local development account password."""

        if self.auth_provider != "local" or not self.password_hash:
            return False

        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.email} ({self.role})>"
