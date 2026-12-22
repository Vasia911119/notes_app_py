from django.shortcuts import render

from .models import Note


def home(request):
    notes = Note.objects.select_related("category").order_by("id")
    return render(request, "notes/home.html", {"notes": notes})
