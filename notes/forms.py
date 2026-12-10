from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Provide form fields for creating and editing notes."""

    class Meta:
        """Configure the model and fields used by the form."""

        model = Note
        fields = ["title", "content"]