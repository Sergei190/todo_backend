from django.apps import AppConfig

class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'todo_project.apps.tasks'
    verbose_name = 'Менеджер задач'

    def ready(self):
        """
        Вызывается при готовности приложения.
        Здесь можно подключить сигналы, настроить прочую логику инициализации.
        """
        import todo_project.apps.tasks.signals  # noqa F401