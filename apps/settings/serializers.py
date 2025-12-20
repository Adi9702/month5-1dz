from rest_framework import serializers

from apps.settings.models import Category
from apps.settings.models import Models

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title']
        # fields = "__all__"  - это второй вариант

class ModelsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Models
        fields = ['id', 'title']