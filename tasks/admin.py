
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'priority',
        'due_date',
        'is_completed',
        'created_at',
    )

    list_filter = (
        'priority',
        'is_completed',
        'created_at',
    )

    search_fields = (
        'title',
        'description',
    )

    list_editable = (
        'priority',
        'is_completed',
    )

    ordering = ('-created_at',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Task Information', {
            'fields': ('title', 'description')
        }),

        ('Task Settings', {
            'fields': ('priority', 'due_date', 'is_completed')
        }),

        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
