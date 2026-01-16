from django.shortcuts import render, redirect
from .models import Task
from datetime import date

def task_list(request):
    tasks = Task.objects.all().order_by('completed', 'priority', 'due_date')
    today = date.today()

    if request.method == 'POST':
        title = request.POST['title']
        priority = request.POST['priority']
        due_date = request.POST['due_date']

        Task.objects.create(
            title=title,
            priority=priority,
            due_date=due_date
        )
        return redirect('/')

    return render(request, 'todo/task_list.html', {
        'tasks': tasks,
        'today': today
    })

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('/')
