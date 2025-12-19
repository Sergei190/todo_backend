from django.contrib import admin
from django.utils.html import format_html
from .models.task import Task
from .models.category import Category

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'user',
        'display_categories',
        'created_at',
        'due_date',
        'completed',
        'is_overdue_badge'
    )

    list_filter = (
        'completed',
        'created_at',
        'due_date',
        'categories',
        'user',
    )

    search_fields = ('title', 'description', 'user__username', 'user__email')

    list_editable = ('completed',)

    readonly_fields = ('id', 'created_at')

    list_select_related = ('user',)
    list_prefetch_related = ('categories',)

    def display_categories(self, obj):
        """Отображает список категорий в виде строки."""
        return ", ".join([cat.name for cat in obj.categories.all()])
    display_categories.short_description = 'Категории'

    def is_overdue_badge(self, obj):
        """Отображает визуальный индикатор просроченной задачи."""
        if obj.is_overdue:
            return format_html('<span style="color: red; font-weight: bold;">ПРОСРОЧЕНО</span>')
        return format_html('<span style="color: green;">Актуально</span>')
    is_overdue_badge.short_description = 'Статус'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'task_count')

    search_fields = ('name', 'description')

    readonly_fields = ('id',)

    def task_count(self, obj):
        """Отображает количество задач, привязанных к категории."""
        return obj.tasks.count()
    task_count.short_description = 'Количество задач'