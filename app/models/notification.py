
"""
CreditBridge notification model.

Stores notifications sent to CreditBridge users,
such as application updates and lecturer decisions.
"""

from datetime import datetime, timezone

from app.extensions import db


class Notification(db.Model):
    """Represents a notification sent to a CreditBridge user."""

    __tablename__ = "notifications"

    # ---------------------------------------------------------
    # Primary key
    # ---------------------------------------------------------

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # ---------------------------------------------------------
    # Notification recipient
    # ---------------------------------------------------------

    # The user who receives this notification.
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    recipient = db.relationship(
        "User",
        foreign_keys=[user_id],
        backref=db.backref(
            "notifications",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Related application
    # ---------------------------------------------------------

    # A notification may relate to a specific application.
    # It can remain empty for general account notifications.
    application_id = db.Column(
        db.String(10),
        db.ForeignKey("applications.id"),
        nullable=True,
        index=True
    )

    application = db.relationship(
        "Application",
        backref=db.backref(
            "notifications",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Related application module
    # ---------------------------------------------------------

    # Optional: identifies the specific module involved.
    module_id = db.Column(
        db.Integer,
        db.ForeignKey("application_modules.id"),
        nullable=True,
        index=True
    )

    module = db.relationship(
        "ApplicationModule",
        backref=db.backref(
            "notifications",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Notification content
    # ---------------------------------------------------------

    # Examples:
    # application_submitted
    # lecturer_approved
    # lecturer_rejected
    # application_finalized
    # document_uploaded
    notification_type = db.Column(
        db.String(50),
        nullable=False,
        index=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    message = db.Column(
        db.Text,
        nullable=False
    )

    # ---------------------------------------------------------
    # Read status
    # ---------------------------------------------------------

    is_read = db.Column(
        db.Boolean,
        nullable=False,
        default=False,
        index=True
    )

    read_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    # ---------------------------------------------------------
    # Timestamp
    # ---------------------------------------------------------

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __repr__(self):
        return (
            f"<Notification id={self.id} "
            f"user_id={self.user_id} "
            f"type={self.notification_type} "
            f"read={self.is_read}>"
        )
