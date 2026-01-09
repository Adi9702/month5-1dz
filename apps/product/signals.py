#  если в базе данных произошли изменения сработают сигналы

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
# post_save — сигнал, который срабатывает после сохранения объекта (создание или изменение)
# post_delete — сигнал, который срабатывает после удаления объекта
# receiver — декоратор, который связывает функцию с сигналом

from apps.product.models import ProductImage, Product
from apps.product.cache import bump_products_ver
from apps.settings.models import Category

# Функция bump_products_ver() увеличивает версию кэша

@receiver([post_save, post_delete], sender=Product)
def invalidate_products_cache(sender, instance, **kwargs):
    bump_products_ver()

@receiver([post_save, post_delete], sender=ProductImage)
def invalidate_products_images_cache(sender, instance, **kwargs):
    bump_products_ver()

@receiver([post_save, post_delete], sender=Category)
def invalidate_category_cache(sender, instance, **kwargs):
    bump_products_ver()