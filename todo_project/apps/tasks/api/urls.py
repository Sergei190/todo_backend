from django.urls import path
from .views import commands, queries

app_name = 'tasks_api'

urlpatterns = [
    path('commands/tasks/', commands.create_task, name='command-create-task'),
    path('commands/tasks/<str:pk>/', commands.update_task, name='command-update-task'),
    path('commands/tasks/<str:pk>/delete/', commands.delete_task, name='command-delete-task'),
    path('commands/tasks/<str:pk>/complete/', commands.complete_task, name='command-complete-task'),

    path('queries/tasks/', queries.list_tasks, name='query-list-tasks'),
    path('queries/tasks/<str:pk>/', queries.retrieve_task, name='query-retrieve-task'),

    path('commands/categories/', commands.create_category, name='command-create-category'),

    path('queries/categories/', queries.list_categories, name='query-list-categories'),
    path('queries/categories/<str:pk>/', queries.retrieve_category, name='query-retrieve-category'),
]