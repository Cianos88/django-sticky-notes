from django.test import TestCase
from django.urls import reverse

from .models import Note


class NoteListViewTests(TestCase):
    """Tests for the notes list page."""

    def test_note_list_page_loads(self):
        """Check that the notes page loads and shows its heading."""
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "My Sticky Notes")

    def test_note_can_be_created(self):
        """Check that submitting the form creates a note."""
        response = self.client.post(
            reverse("note_list"),
            {"title": "Man Utd match", "content": "Check the score."},
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 1)

        note = Note.objects.get()
        self.assertEqual(note.title, "Man Utd match")

    def test_note_can_be_edited(self):
        """Check that submitting changes updates a note."""
        note = Note.objects.create(
            title="Man Utd match",
            content="Before the match.",
        )

        response = self.client.post(
            reverse("note_edit", args=[note.pk]),
            {"title": "Man Utd match", "content": "After the match."},
        )

        self.assertEqual(response.status_code, 302)

        note.refresh_from_db()
        self.assertEqual(note.content, "After the match.")

    def test_saved_note_appears_on_list(self):
        """Check that a saved note is shown on the page."""
        Note.objects.create(
            title="Man Utd match",
            content="Check the score.",
        )

        response = self.client.get(reverse("note_list"))

        self.assertContains(response, "Man Utd match")
        self.assertContains(response, "Check the score.")
        
    def test_note_can_be_deleted(self):
        """Check that submitting a delete request removes a note."""
        note = Note.objects.create(
            title="Man Utd match",
            content="Delete this note.",
        )

        response = self.client.post(
            reverse("note_delete", args=[note.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(pk=note.pk).exists())