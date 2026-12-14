
from datetime import date
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from django.db import models
from django.db.models import Q
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Task


# ==========================================
# DASHBOARD
# ==========================================
@login_required
def dashboard(request):

    tasks = Task.objects.filter(user=request.user)

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        is_completed=True
    ).count()

    pending_tasks = tasks.filter(
        is_completed=False
    ).count()

    high_priority_tasks = tasks.filter(
        priority='high',
        is_completed=False
    ).count()

    progress = (
        round((completed_tasks / total_tasks) * 100)
        if total_tasks > 0 else 0
    )

    recent_tasks = tasks[:5]

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'high_priority_tasks': high_priority_tasks,
        'progress': progress,
        'recent_tasks': recent_tasks,
    }

    return render(request, 'dashboard.html', context)


# ==========================================
# ADD TASK
# ==========================================
@login_required
def add_task(request):

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        priority = request.POST.get('priority', 'medium')
        due_date = request.POST.get('due_date') or None

        # TITLE VALIDATION

        if len(title) < 3:
            messages.error(
                request,
                'Task title must contain at least 3 characters!'
            )
            return redirect('add_task')

        if len(title) > 200:
            messages.error(
                request,
                'Task title cannot exceed 200 characters!'
            )
            return redirect('add_task')

        # DESCRIPTION VALIDATION

        if len(description) > 1000:
            messages.error(
                request,
                'Description cannot exceed 1000 characters!'
            )
            return redirect('add_task')

        # PRIORITY VALIDATION

        if priority not in ['low', 'medium', 'high']:
            messages.error(
                request,
                'Please select a valid priority!'
            )
            return redirect('add_task')

        # DUE DATE VALIDATION

        if due_date:

            try:
                due_date = date.fromisoformat(due_date)

            except ValueError:
                messages.error(
                    request,
                    'Please enter a valid due date!'
                )
                return redirect('add_task')

            if due_date < timezone.localdate():
                messages.error(
                    request,
                    'Due date cannot be in the past!'
                )
                return redirect('add_task')

        # CREATE TASK

        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )

        messages.success(
            request,
            'Task created successfully!'
        )

        return redirect('all_tasks')

    return render(request, 'add_task.html')


# ==========================================
# ALL TASKS
# ==========================================

@login_required
def all_tasks(request):

    tasks = Task.objects.filter(user=request.user)

    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')
    priority = request.GET.get('priority', '')
    sort = request.GET.get('sort', 'newest')

    today = timezone.localdate()

    # SEARCH

    if query:
        tasks = tasks.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    # STATUS FILTER

    if status == 'pending':
        tasks = tasks.filter(is_completed=False)

    elif status == 'completed':
        tasks = tasks.filter(is_completed=True)

    elif status == 'overdue':
        tasks = tasks.filter(
            is_completed=False,
            due_date__lt=today
        )

    # PRIORITY FILTER

    if priority in ['low', 'medium', 'high']:
        tasks = tasks.filter(priority=priority)

    # SORTING

    if sort == 'oldest':

        tasks = tasks.order_by('created_at')

    elif sort == 'due_date':

        tasks = tasks.order_by(
            models.F('due_date').asc(nulls_last=True),
            '-created_at'
        )

    elif sort == 'priority':

        tasks = tasks.order_by(
            models.Case(
                models.When(priority='high', then=1),
                models.When(priority='medium', then=2),
                models.When(priority='low', then=3),
                default=4,
                output_field=models.IntegerField()
            ),
            '-created_at'
        )

    else:

        tasks = tasks.order_by('-created_at')

    # PAGINATION

    paginator = Paginator(tasks, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'tasks': page_obj,
        'page_obj': page_obj,
        'query': query,
        'status': status,
        'priority': priority,
        'sort': sort,
        'today': today,
    }

    return render(request, 'all_tasks.html', context)



# ==========================================
# EDIT TASK
# ==========================================
@login_required
def edit_task(request, task_id):

    task = get_object_or_404(
    Task,
    id=task_id,
    user=request.user
)

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        priority = request.POST.get('priority', 'medium')
        due_date = request.POST.get('due_date') or None

        # TITLE VALIDATION

        if len(title) < 3:
            messages.error(
                request,
                'Task title must contain at least 3 characters!'
            )
            return redirect('edit_task', task_id=task.id)

        if len(title) > 200:
            messages.error(
                request,
                'Task title cannot exceed 200 characters!'
            )
            return redirect('edit_task', task_id=task.id)

        # DESCRIPTION VALIDATION

        if len(description) > 1000:
            messages.error(
                request,
                'Description cannot exceed 1000 characters!'
            )
            return redirect('edit_task', task_id=task.id)

        # PRIORITY VALIDATION

        if priority not in ['low', 'medium', 'high']:
            messages.error(
                request,
                'Please select a valid priority!'
            )
            return redirect('edit_task', task_id=task.id)

        # DUE DATE VALIDATION

        if due_date:

            try:
                due_date = date.fromisoformat(due_date)

            except ValueError:
                messages.error(
                    request,
                    'Please enter a valid due date!'
                )
                return redirect('edit_task', task_id=task.id)

            if due_date < timezone.localdate():
                messages.error(
                    request,
                    'Due date cannot be in the past!'
                )
                return redirect('edit_task', task_id=task.id)

        # UPDATE TASK

        task.title = title
        task.description = description
        task.priority = priority
        task.due_date = due_date
        task.is_completed = request.POST.get('is_completed') == 'on'

        task.save()

        messages.success(
            request,
            'Task updated successfully!'
        )

        return redirect('all_tasks')

    return render(
        request,
        'edit_task.html',
        {'task': task}
    )


# ==========================================
# DELETE TASK
# ==========================================
@login_required
def delete_task(request, task_id):

    task = get_object_or_404(
    Task,
    id=task_id,
    user=request.user
)

    if request.method == 'POST':

        task.delete()

        messages.success(
            request,
            'Task deleted successfully!'
        )

        return redirect('all_tasks')

    return render(
        request,
        'delete_task.html',
        {'task': task}
    )


# ==========================================
# TOGGLE TASK STATUS
# ==========================================
@login_required
def toggle_task(request, task_id):

    task = get_object_or_404(
    Task,
    id=task_id,
    user=request.user
)

    if request.method == 'POST':

        task.is_completed = not task.is_completed

        task.save()

        if task.is_completed:

            messages.success(
                request,
                'Task marked as completed!'
            )

        else:

            messages.info(
                request,
                'Task marked as pending!'
            )

    return redirect('all_tasks')


