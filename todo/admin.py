from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status_colored', 'deadline_colored', 'created_at', 'updated_at')
    list_filter = ('is_active', 'is_shared', 'is_completed', 'deadline', 'created_at')
    search_fields = ('title', 'description')
    date_hierarchy = 'deadline'
    list_editable = ('is_active', 'is_shared', 'is_completed')
    ordering = ('-deadline', '-created_at')

    # Fieldset ilə formu qruplaşdırmaq
    fieldsets = (
        (None, {
            'fields': ('title', 'description')
        }),
        ('Status', {
            'fields': ('is_active', 'is_shared', 'is_completed')
        }),
        ('Dates', {
            'fields': ('deadline',)
        }),
    )

    # Statusları rənglə göstərmək üçün custom column
    def status_colored(self, obj):
        if obj.is_completed:
            color = 'green'
            text = 'Completed'
        elif obj.is_active:
            color = 'blue'
            text = 'Active'
        else:
            color = 'orange'
            text = 'Pending'
        return format_html('<b><span style="color: {};">{}</span></b>', color, text)
    status_colored.short_description = 'Status'

    # Deadline-a görə rəng
    def deadline_colored(self, obj):
        if obj.deadline < timezone.now() and not obj.is_completed:
            color = 'red'
        else:
            color = 'black'
        return format_html('<span style="color: {};">{}</span>', color, obj.deadline.strftime('%Y-%m-%d %H:%M'))
    deadline_colored.short_description = 'Deadline'
