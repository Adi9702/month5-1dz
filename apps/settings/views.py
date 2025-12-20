from django.shortcuts import render
from rest_framework.generics import ListAPIView

from apps.settings.models import Category, Models
from apps.settings.serializers import CategorySerializer, ModelsSerializers

class CategoryAPIView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    