# Неа все равно не поняла эту часть!!
# сериализатор делает данные понятными для фронтенда или API-клиента
from rest_framework import serializers

from apps.product.models import Product, ProductImage

# превращает изображения товара в JSON формат
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'sort']

class ProductSerializer(serializers.ModelSerializer):
    category_title = serializers.CharField(source='category.title', read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    new_images = serializers.ListField(child=serializers.ImageField(), write_only=True, required=False)
    # поле для загрузки новых изображений при создании продукта

    class Meta:
        model = Product
        fields = ['id', 'title', 'description', 'price', 'category', 'category_title', 'images', 'created_at']

    # тут создаем метод для обработки создания продукта с изображениями   
    def create(self, validated_data):
        images_data = validated_data.pop('images', [])
        product = Product.objects.create(**validated_data)
        for image_data in images_data:
            ProductImage.objects.create(product=product, **image_data)
        return product