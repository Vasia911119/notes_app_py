from datetime import date

from django.shortcuts import render

TEST_NOTES = [
    {
        "title": "Перша нотатка",
        "content": "Це тестова нотатка для головної сторінки застосунку Notes App.",
        "created_at": date(2026, 12, 19),
    },
    {
        "title": "Список покупок",
        "content": "Молоко, хліб, кава і фрукти до вечері.",
        "created_at": date(2026, 12, 18),
    },
    {
        "title": "Ідеї для проєкту",
        "content": "Додати створення нотаток, редагування і видалення. Зберегти дані у базі даних.",
        "created_at": date(2026, 12, 17),
    },
]


def home(request):
    return render(request, "notes/home.html", {"notes": TEST_NOTES})
