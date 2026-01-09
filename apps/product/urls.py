# этот файл отвечает за маршрутизацию запросов
from django.urls import path
from apps.product.views import ProductListAPIView, ProductDetailAPIView, ProductCreateAPIView


urlpatterns = [
    path("products/", ProductListAPIView.as_view(), name='products'),
    # тут клиент запросил продукты, и он получит список продуктов
    path("products/<int:id>/", ProductDetailAPIView.as_view(), name='product-detail'),
    # тут клиент запросил конкретный продукт по id и получит его детали
    path("products/create/", ProductCreateAPIView.as_view(), name="product-create"),
]

