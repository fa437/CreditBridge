
"""
CreditBridge decision model.

Stores lecturer decisions for individual modules within
a credit-recognition application.
"""

from datetime import datetime, timezone

from app.extensions import db


class Decision(db.Model):
    """Represents a lecturer's decision on an application module."""

    __tablename__ = "decisions"

    # ---------------------------------------------------------
    # Primary key
    # ---------------------------------------------------------

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # ---------------------------------------------------------
    # Application module relationship
    # ---------------------------------------------------------

    module_id = db.Column(
        db.Integer,
        db.ForeignKey("application_modules.id"),
        nullable=False,
        index=True
    )

    module = db.relationship(
        "ApplicationModule",
        backref=db.backref(
            "decisions",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    # ---------------------------------------------------------
    # Lecturer relationship
    # ---------------------------------------------------------

    lecturer_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    lecturer = db.relationship(
        "User",
        foreign_keys=[lecturer_id],
        backref=db.backref(
            "lecturer_decisions",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Decision
    # ---------------------------------------------------------

    decision = db.Column(
        db.String(20),
        nullable=False,
        default="Pending",
        index=True
    )

    # Possible decisions:
    #
    # Pending
    # Recognized
    # Not recognized

    # ---------------------------------------------------------
    # Grade
    # ---------------------------------------------------------

    grade = db.Column(
        db.String(20),
        nullable=True
    )

    # ---------------------------------------------------------
    # Rejection reason
    # ---------------------------------------------------------

    rejection_reason = db.Column(
        db.Text,
        nullable=True
    )

    # ---------------------------------------------------------
    # Document verification
    # ---------------------------------------------------------

    documents_checked = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    # ---------------------------------------------------------
    # Lecturer signature
    # ---------------------------------------------------------

    # Stores the filename/reference only.
    # Actual signature files will be stored securely
    # outside the database.

    signature_filename = db.Column(
        db.String(255),
        nullable=True
    )

    # ---------------------------------------------------------
    # Decision date
    # ---------------------------------------------------------

    decision_date = db.Column(
        db.Date,
        nullable=True
    )

    # ---------------------------------------------------------
    # Timestamps
    # ---------------------------------------------------------

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    reviewed_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __repr__(self):
        return (
            f"<Decision id={self.id} "
            f"module_id={self.module_id} "
            f"lecturer_id={self.lecturer_id} "
            f"decision={self.decision}>"
        )
