from django.db import models


class Note(models.Model):
    """Store a note with a title and content."""

    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        """Return the note title for display."""
        return self.title