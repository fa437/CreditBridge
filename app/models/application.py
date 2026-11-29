
"""
CreditBridge application model.

An application represents one student's request for recognition
of previously completed university studies.
"""

from datetime import datetime, timezone
from uuid import uuid1

from app.extensions import db


def generate_application_id():
    """Generate a unique 10-character UUID1-based application ID."""

    # Generate a UUID version 1.
    # Convert it to hexadecimal and take the first 10 characters.
    return uuid1().hex[:10].upper()


class Application(db.Model):
    """Represents a credit-recognition application."""

    __tablename__ = "applications"

    # ---------------------------------------------------------
    # Primary key
    # ---------------------------------------------------------

    # Short application ID generated from UUID1.
    # Example: A8F3C1D47B
    id = db.Column(
        db.String(10),
        primary_key=True,
        default=generate_application_id
    )

    # ---------------------------------------------------------
    # Student relationship
    # ---------------------------------------------------------

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    student = db.relationship(
        "User",
        foreign_keys=[student_id],
        backref=db.backref(
            "applications",
            lazy=True
        )
    )

    # ---------------------------------------------------------
    # Previous university information
    # ---------------------------------------------------------

    university = db.Column(
        db.String(255),
        nullable=False
    )

    program = db.Column(
        db.String(150),
        nullable=False
    )

    # ---------------------------------------------------------
    # Application status
    # ---------------------------------------------------------

    status = db.Column(
        db.String(30),
        nullable=False,
        default="Draft",
        index=True
    )

    # Possible statuses:
    #
    # Draft
    # Pending review
    # Lecturer approved
    # Lecturer rejected
    # Approved
    # Rejected
    # Withdrawn

    # ---------------------------------------------------------
    # Submission information
    # ---------------------------------------------------------

    submitted_at = db.Column(
        db.DateTime(timezone=True),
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
            f"<Application {self.id} "
            f"student={self.student_id} "
            f"status={self.status}>"
        )
