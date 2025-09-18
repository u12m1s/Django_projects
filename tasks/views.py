from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from .serializers import TaskSerializer
from rest_framework import viewsets, permissions


def task_list(request):
    """Представление для отображения списка всех задач с фильтрацией."""
    status_filter = request.GET.get('status', 'all')
    all_tasks = Task.objects.all()

    if status_filter == 'active':
        tasks = all_tasks.filter(is_done=False)
    elif status_filter == 'completed':
        tasks = all_tasks.filter(is_done=True)
    else:
        tasks = all_tasks

    total_count = all_tasks.count()
    active_count = all_tasks.filter(is_done=False).count()
    completed_count = all_tasks.filter(is_done=True).count()

    context = {
        'tasks': tasks,
        'status_filter': status_filter,
        'total_count': total_count,
        'active_count': active_count,
        'completed_count': completed_count,
    }

    return render(request, 'tasks/task_list.html', context)

def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/confirm_delete.html', {'task': task})


def toggle_task_status(request, pk):
    """Представление для отметки задачи как выполненной/невыполненной."""
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save()

    next_url = request.POST.get('next', request.GET.get('next'))
    if next_url:
        return redirect(next_url)
    return redirect('tasks:task_list')

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by('-created_at')
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save()