from todo.models import Task
from django.shortcuts import render


def home(request):
    tasks = Task.objects.filter(is_completed=False).order_by('updated_at')
    completed_task = Task.objects.filter(is_completed = True)
    context = {
        'completed':completed_task,
        'tasks':tasks
    }
    return render(request, 'home.html', context)