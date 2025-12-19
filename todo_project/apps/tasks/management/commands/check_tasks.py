from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth import get_user_model
from todo_project.apps.tasks.models.task import Task
from todo_project.apps.users.models import UserProfile
from todo_project.apps.tasks.services.notification_service import NotificationService

User = get_user_model()


class Command(BaseCommand):
    help = 'Проверяет задачи на просрочку и отправляет уведомления пользователям, у которых указан Telegram ID.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--verbosity',
            type=int,
            choices=[0, 1, 2],
            default=1,
            help='Уровень детализации вывода (0 - тихий, 1 - нормальный, 2 - подробный).'
        )

    def handle(self, *args, **options):
        verbosity = options['verbosity']

        now = timezone.now()

        overdue_tasks = Task.objects.filter(
            due_date__lt=now,
            completed=False
        ).select_related('user')

        if not overdue_tasks.exists():
            if verbosity >= 1:
                self.stdout.write("Нет просроченных задач.")
            return

        notification_service = NotificationService()

        processed_count = 0
        skipped_no_profile_or_chat_id = 0
        for task in overdue_tasks:
            try:
                try:
                    profile = task.user.profile
                    telegram_chat_id = profile.telegram_chat_id
                except UserProfile.DoesNotExist:
                    if verbosity >= 1:
                        self.stdout.write(
                            f"У пользователя {task.user.id} (username: {task.user.username}) нет профиля UserProfile. Уведомление пропущено."
                        )
                    skipped_no_profile_or_chat_id += 1
                    continue

                if not telegram_chat_id:
                    if verbosity >= 1:
                        self.stdout.write(
                            f"У профиля пользователя {task.user.id} (username: {task.user.username}) нет указанного Telegram ID. Уведомление пропущено."
                        )
                    skipped_no_profile_or_chat_id += 1
                    continue
                notification_service.send_task_reminder(
                    user_id=task.user.id,
                    task_title=task.title,
                    due_date=task.due_date
                )
                if verbosity >= 2:
                    self.stdout.write(
                        f"Уведомление запланировано для отправки пользователю {task.user.id} (Telegram ID: {telegram_chat_id}) о задаче '{task.title}'."
                    )
                processed_count += 1
            except Exception as e:
                if verbosity >= 1:
                    self.stderr.write(
                        f"Ошибка при обработке задачи {task.id} (пользователь {task.user.id}): {e}"
                    )

        if verbosity >= 1:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Проверка завершена. Обработано {processed_count} задач, "
                    f"пропущено {skipped_no_profile_or_chat_id} задач (нет профиля или Telegram ID)."
                )
            )