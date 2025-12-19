from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from todo_project.apps.common.interfaces import TaskServiceInterface, CategoryServiceInterface
from todo_project.apps.tasks.services.task_service import TaskService
from todo_project.apps.common.types import TaskCreateDTO, TaskUpdateDTO, TaskId, CategoryId
from ..serializers import TaskSerializer, CategorySerializer

User = get_user_model()

class TaskCommandView:
    """
    Класс, реализующий команды для управления задачами.
    """

    def __init__(self, task_service: TaskServiceInterface, category_service: CategoryServiceInterface):
        self.task_service = task_service
        self.category_service = category_service

    def create_task(self, data: dict, user: User) -> Response:
        serializer = TaskSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        task_dto: TaskCreateDTO = {
            'title': data['title'],
            'description': data.get('description', ''),
            'due_date': data.get('due_date'),
            'user_id': user.id,
            'category_ids': [CategoryId(cid) for cid in data.get('categories', [])]
        }

        try:
            task_instance = self.task_service.create_task(
                title=task_dto['title'],
                description=task_dto['description'],
                due_date=task_dto['due_date'],
                user=user,
                category_ids=task_dto['category_ids']
            )
            response_serializer = TaskSerializer(task_instance)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def update_task(self, task_id: str, data: dict) -> Response:
        # Подготовка DTO
        task_dto: TaskUpdateDTO = {}
        if 'title' in data:
            task_dto['title'] = data['title']
        if 'description' in data:
            task_dto['description'] = data['description']
        if 'due_date' in data:
            task_dto['due_date'] = data['due_date']
        if 'completed' in data:
            task_dto['completed'] = data['completed']
        if 'categories' in data:
            task_dto['category_ids'] = [CategoryId(cid) for cid in data['categories']]

        try:
            updated_task = self.task_service.update_task(task_id, **task_dto)
            if updated_task:
                response_serializer = TaskSerializer(updated_task)
                return Response(response_serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete_task(self, task_id: str) -> Response:
        try:
            deleted = self.task_service.delete_task(task_id)
            if deleted:
                return Response(status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def complete_task(self, task_id: str) -> Response:
        try:
            updated_task = self.task_service.mark_task_completed(task_id)
            if updated_task:
                response_serializer = TaskSerializer(updated_task)
                return Response(response_serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class CategoryCommandView:
    """
    Класс, реализующий команды для управления категориями.
    """
    def __init__(self, category_service: CategoryServiceInterface):
        self.category_service = category_service

    def create_category(self, data: dict) -> Response:
        serializer = CategorySerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            category_instance = self.category_service.get_or_create_category(
                name=data['name'],
                description=data.get('description')
            )
            response_serializer = CategorySerializer(category_instance)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

task_command_view = TaskCommandView(TaskService(), CategoryService())
category_command_view = CategoryCommandView(CategoryService())


@api_view(['POST'])
def create_task(request):
    return task_command_view.create_task(request.data, request.user)


@api_view(['PUT', 'PATCH'])
def update_task(request, pk):
    return task_command_view.update_task(pk, request.data)


@api_view(['DELETE'])
def delete_task(request, pk):
    return task_command_view.delete_task(pk)


@api_view(['POST'])
def complete_task(request, pk):
    return task_command_view.complete_task(pk)


@api_view(['POST'])
def create_category(request):
    return category_command_view.create_category(request.data)