# честно говоря я не очень поняла эту часть кода
# эта часть отвечает за отображение списка продуктов и деталей продукта

from django.shortcuts import render
from django.db.models import Prefetch
from django.core.cache import cache
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from apps.product.serializers import ProductSerializer

from apps.product.models import ProductImage, Product
from apps.product.serializers import ProductSerializer
from apps.product.filters import ProductFilter
from apps.product.pagination import StandartPagination
from apps.product.cache import build_cache_key

class ProductListAPIView(ListAPIView):
    # отображает список продуктов с возможностью фильтрации, поиска и пагинации
    serializer_class = ProductSerializer
    pagination_class = StandartPagination
    filterset_class = ProductFilter
    search_fields = ("title", )
    ordering = ("-created_at")

    def get_queryset(self):
        # предзагружаем связанные изображения и категории для оптимизации запросов
        images_qs = ProductImage.objects.order_by("sort", "id")
        return (
            Product.objects.filter(is_active=True).select_related("category")
            .prefetch_related(Prefetch("images", queryset=images_qs,
            to_attr='prefetched_iamges'))
        )
    
    def list(self, request, *args, **kwargs):
        # проверяем кэш перед выполнением запроса к базе данных
        key = build_cache_key("products:key", request)
        cached = cache.get(key)

        if cached is not None:
            # если данные есть в кэше, возвращаем их
            return self.get_paginated_response(cached) if isinstance(cached. dict) and "result" in cached else super().list(request, *args, **kwargs)

        response = super().list(request, *args, **kwargs)
        # сохраняем данные в кэш после получения ответа от сервера

        cache.set(key, response.data, timeout=60)
        return response
    # кэшируем список продуктов на 60 секунд

class ProductDetailAPIView(RetrieveAPIView):
    # отображает детали конкретного продукта по его id
    serializer_class = ProductSerializer
    lookup_field = "id"

    def get_queryset(self):
        # предзагружаем связанные категории и изображения для оптимизации запросов
        return (
            Product.objects
            .select_related("category")
            .prefetch_related("images")
        )

    def retrieve(self, request, *args, **kwargs):
        # проверяем кэш перед выполнением запроса к базе данных
        key = build_cache_key("product:detail", request)
        cached = cache.get(key) 
        if cached is not None:
            return Response(cached)

        response = super().retrieve(request, *args, **kwargs)
        # сохраняем данные в кэш после получения ответа от сервера
        cache.set(key, response.data, timeout=300)
        return response
    
class ProductCreateAPIView(CreateAPIView):
    serializer_class = ProductSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        return Response({
            "id": product.id,
            "title": product.title,
            "message": "Продукт успешно создан"
        }, status=status.HTTP_201_CREATED)