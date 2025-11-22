
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm


# --- Signup View ---

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after signup
            return redirect('task-list')  # Redirect to task dashboard
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

# --- Task List View with Filtering and Search---
@login_required
def task_list(request):
    tasks = Task.objects.filter(owner=request.user)

    # Get query parameters
    status = request.GET.get('status')
    priority = request.GET.get('priority')
    due_filter = request.GET.get('due')
    search = request.GET.get('search')
    sort = request.GET.get('sort')

    # Apply filters
    if status:
        tasks = tasks.filter(status=status)
    if priority:
        tasks = tasks.filter(priority=priority)
    if search:
        tasks = tasks.filter(title__icontains=search) | tasks.filter(description__icontains=search)

    # Due date filter
    from datetime import date, timedelta
    today = date.today()
    if due_filter == 'today':
        tasks = tasks.filter(due_date=today)
    elif due_filter == 'week':
        week_end = today + timedelta(days=7)
        tasks = tasks.filter(due_date__range=[today, week_end])
    elif due_filter == 'overdue':
        tasks = tasks.filter(due_date__lt=today)

    # Sorting
    if sort == 'newest':
        tasks = tasks.order_by('-created_at')
    elif sort == 'oldest':
        tasks = tasks.order_by('created_at')

    return render(request, 'tasks/task_list.html', {'tasks': tasks})

# --- Task Detail View ---
@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    return render(request, 'tasks/task_detail.html', {'task': task})

# --- Task Create View ---
@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect('task-list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

# --- Task Update View ---
@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task-list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form})

# --- Task Delete View ---
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task-list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})
