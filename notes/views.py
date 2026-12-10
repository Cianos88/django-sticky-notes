from django.shortcuts import get_object_or_404, redirect, render

from .forms import NoteForm
from .models import Note


def note_list(request):
    """Display notes and handle note creation."""
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm()

    notes = Note.objects.all().order_by("-id")

    return render(
        request,
        "notes/note_list.html",
        {"notes": notes, "form": form},
    )


def note_delete(request, pk):
    """Delete the selected note after a POST request."""
    if request.method == "POST":
        note = get_object_or_404(Note, pk=pk)
        note.delete()

    return redirect("note_list")


def note_edit(request, pk):
    """Display the edit form and save valid changes."""
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)

    return render(
        request,
        "notes/note_edit.html",
        {"form": form, "note": note},
    )