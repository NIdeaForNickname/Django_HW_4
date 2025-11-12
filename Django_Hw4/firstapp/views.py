from django.shortcuts import render
from operator import itemgetter
from itertools import groupby

# Create your views here.
def day_tasks(request):
    # Пример списка задач (в реальном приложении можно брать из БД)
    tasks = [
        {"title": "Go for a run", "time": "07:30", "completed": True, "category": "Health"},
        {"title": "Meeting", "time": "10:00", "completed": False, "category": "Work"},
        {"title": "Review", "time": "11:00", "completed": True, "category": "Work"},
        {"title": "Groceries", "time": "17:30", "completed": False, "category": "Household tasks"},
    ]

    # Сортируем по категории, чтобы groupby сработал корректно
    tasks.sort(key=itemgetter("category"))
    grouped = {
        category: list(items)
        for category, items in groupby(tasks, key=itemgetter("category"))
    }



    return render(request, "main.html", {"grouped_tasks": grouped})