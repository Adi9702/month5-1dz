# Позволяет фильтровать продукты по цене (min_price, max_price), категории и статусу активности
import django_filters
from apps.product.models import Product

class ProductFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name="price", lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr='lte')

    class Meta:
        model = Product
        fields = ('category', 'is_active')

        