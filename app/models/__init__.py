
"""
CreditBridge database models.

Import all models here so SQLAlchemy and Flask-Migrate
can discover every database table.
"""

from app.models.user import User
from app.models.application import Application
from app.models.module import ApplicationModule
from app.models.document import Document
from app.models.decision import Decision
from app.models.notification import Notification
from app.models.status_history import StatusHistory

# Make the models available when importing from app.models.
__all__ = ["User",
           "Application",
		   "ApplicationModule",
		   "Document",
		   "Decision",
		   "Notification",
		   "StatusHistory"
		   ]

