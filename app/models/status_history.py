
"""
CreditBridge status history model.

Records every status change made to a credit-recognition
application, allowing students and staff to track its history.
"""

from datetime import datetime, timezone

from app.extensions import db


class StatusHistory(db.Model):
    """Represents one status change within an application."""

    __tablename__ = "status_history"

    # ---------------------------------------------------------
    # Primary key
    # ---------------------------------------------------------

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # ---------------------------------------------------------
    # Related application
    # ---------------------------------------------------------

    application_id = db.Column(
        db.String(10),
        db.ForeignKey("applications.id"),
        nullable=False,
        index=True
    )

    application = db.relationship(
        "Application",
        backref=db.backref(
            "status_history",
            lazy=True,
            cascade="all, delete-orphan",
            order_by="StatusHistory.created_at"
        )
    )

    # ---------------------------------------------------------
    # Related module (optional)
    # ---------------------------------------------------------

    # Some status changes apply to the entire application.
    # Others may relate to a specific module.
    module_id = db.Column(
        db.Integer,
        db.ForeignKey("application_modules.id"),
        nullable=True,
        index=True
    )

    module = db.relationship(
        "ApplicationModule",
        backref=db.backref(
            "status_history",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # User who made the change
    # ---------------------------------------------------------

    # Can be NULL when a status change is performed
    # automatically by the system.
    changed_by_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    changed_by = db.relationship(
        "User",
        foreign_keys=[changed_by_id],
        backref=db.backref(
            "status_changes",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Status information
    # ---------------------------------------------------------

    previous_status = db.Column(
        db.String(30),
        nullable=True
    )

    new_status = db.Column(
        db.String(30),
        nullable=False,
        index=True
    )

    # ---------------------------------------------------------
    # Additional information
    # ---------------------------------------------------------

    # Optional explanation for the status change.
    note = db.Column(
        db.Text,
        nullable=True
    )

    # ---------------------------------------------------------
    # Timestamp
    # ---------------------------------------------------------

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        index=True
    )

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __repr__(self):
        return (
            f"<StatusHistory id={self.id} "
            f"application_id={self.application_id} "
            f"status={self.previous_status} -> "
            f"{self.new_status}>"
        )
