from rest_framework import serializers
from django.contrib.auth import get_user_model
from ..models.task import Task
from ..models.category import Category

User = get_user_model()

class CategorySerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Category.
    Используется как для чтения, так и для записи.
    """
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class TaskSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Task.
    Поддерживает вложенное отображение категорий и пользователя.
    """
    categories = CategorySerializer(many=True, read_only=True)

    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        write_only=True,
        many=True,
        required=False
    )

    user_id = serializers.IntegerField(source='user.id', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'created_at', 'due_date',
            'completed', 'categories', 'category_ids', 'user_id'
        ]

    def create(self, validated_data):
        """
        Переопределяем метод create, чтобы обработать привязку категорий.
        """
        category_ids = validated_data.pop('category_ids', [])
        task = Task.objects.create(**validated_data)
        if category_ids:
            task.categories.set(category_ids)
        return task

    def update(self, instance, validated_data):
        """
        Переопределяем метод update, чтобы обработать обновление категорий.
        """
        category_ids = validated_data.pop('category_ids', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if category_ids is not None:
            instance.categories.set(category_ids)

        return instance