from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteTests(TestCase):

    def test_create_note(self):
        note = Note.objects.create(
            title="My first note",
            content="Testing my sticky notes application"
        )
        self.assertEqual(note.title, "My first note")

    def test_note_list_page(self):
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)

    def test_create_note_page(self):
        response = self.client.get(reverse("note_create"))
        self.assertEqual(response.status_code, 200)
