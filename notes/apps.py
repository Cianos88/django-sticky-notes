from django.apps import AppConfig


class NotesConfig(AppConfig):
    """Configure the notes application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notes"