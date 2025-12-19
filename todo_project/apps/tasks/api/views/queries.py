from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from todo_project.apps.common.interfaces import TaskServiceInterface, CategoryServiceInterface
from todo_project.apps.tasks.services.task_service import TaskService
from todo_project.apps.common.types import TaskResponseDTO, CategoryResponseDTO, TaskId, CategoryId
from ..serializers import TaskSerializer, CategorySerializer

User = get_user_model()


class TaskQueryView:
    """
    Класс, реализующий запросы (queries) для получения задач.
    """

    def __init__(self, task_service: TaskServiceInterface):
        self.task_service = task_service

    def list_tasks(self, user: User) -> Response:
        try:
            task_instances = self.task_service.list_tasks_for_user(user)
            response_serializer = TaskSerializer(task_instances, many=True)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve_task(self, task_id: str) -> Response:
        try:
            task_instance = self.task_service.get_task_by_id(task_id)
            if task_instance:
                response_serializer = TaskSerializer(task_instance)
                return Response(response_serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class CategoryQueryView:
    """
    Класс, реализующий запросы (queries) для получения категорий.
    """

    def __init__(self, category_service: CategoryServiceInterface):
        self.category_service = category_service

    def list_categories(self) -> Response:
        try:
            category_instances = self.category_service.get_all_categories()
            response_serializer = CategorySerializer(category_instances, many=True)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve_category(self, category_id: str) -> Response:
        try:
            category_instance = self.category_service.get_category_by_id(category_id)
            if category_instance:
                response_serializer = CategorySerializer(category_instance)
                return Response(response_serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Category not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

task_query_view = TaskQueryView(TaskService())
category_query_view = CategoryQueryView(CategoryService())


@api_view(['GET'])
def list_tasks(request):
    return task_query_view.list_tasks(request.user)


@api_view(['GET'])
def retrieve_task(request, pk):
    return task_query_view.retrieve_task(pk)


@api_view(['GET'])
def list_categories(request):
    return category_query_view.list_categories()


@api_view(['GET'])
def retrieve_category(request, pk):
    return category_query_view.retrieve_category(pk)