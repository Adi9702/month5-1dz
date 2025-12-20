from rest_framework import serializers

from apps.settings.models import Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title']
        # fields = "__all__"  - это второй вариант

