from django.shortcuts import render


def hello_notes(request):
    return render(request, "notes/hello_notes.html")
