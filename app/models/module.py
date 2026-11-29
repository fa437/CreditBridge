
"""
CreditBridge application module model.

Each application can contain multiple modules.
Each module represents one previously completed course
for which the student requests credit recognition at THD.
"""

from datetime import datetime, timezone

from app.extensions import db


class ApplicationModule(db.Model):
    """Represents one module within a recognition application."""

    __tablename__ = "application_modules"

    # ---------------------------------------------------------
    # Primary key
    # ---------------------------------------------------------

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # ---------------------------------------------------------
    # Application relationship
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
            "modules",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    # ---------------------------------------------------------
    # Previous university course information
    # ---------------------------------------------------------

    original_course = db.Column(
        db.String(255),
        nullable=False
    )

    original_course_german = db.Column(
        db.String(255),
        nullable=True
    )

    original_course_english = db.Column(
        db.String(255),
        nullable=True
    )

    original_credits = db.Column(
        db.Numeric(6, 2),
        nullable=False
    )

    sws = db.Column(
        db.Numeric(5, 2),
        nullable=True
    )

    completed_semester = db.Column(
        db.String(50),
        nullable=True
    )

    completed_year = db.Column(
        db.Integer,
        nullable=True
    )

    # ---------------------------------------------------------
    # THD target module information
    # ---------------------------------------------------------

    target_module_id = db.Column(
        db.String(50),
        nullable=True
    )

    target_course = db.Column(
        db.String(255),
        nullable=True
    )

    target_credits = db.Column(
        db.Numeric(6, 2),
        nullable=True
    )

    module_type = db.Column(
        db.String(30),
        nullable=True
    )

    # Possible module types:
    #
    # Compulsory
    # AWP
    # FWP
    # Elective

    # ---------------------------------------------------------
    # Additional course information
    # ---------------------------------------------------------

    description = db.Column(
        db.Text,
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
            f"<ApplicationModule id={self.id} "
            f"course={self.original_course!r}>"
        )
