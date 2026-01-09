from django.contrib import admin
from django.utils.html import format_html
# функция которая позволяет безопасно вставлять HTML в админку (например, показать картинку)
from apps.product.models import ProductImage, Product

class ProductImageInline(admin.TabularInline):
# класс для отображения изображений продукта в админке продукта
    model = ProductImage
    extra = 1 
    fields = ("sort", "image", "image_preview")

    def image_preview(self, obj):
    # метод для отображения превью изображения в админке
        if obj  and obj.image:
            return format_html('<img src="{}" style="height:60px;border-radius:8px;" />', obj.image.url)
        return '-'
    image_preview.short_description = "Preview"

@admin.register(Product)
# регистрируем модель Product в админке
class ProductAdmin(admin.ModelAdmin):
    # админка для модели продукта
    list_display = ["id", 'title', 'category', 'is_active']
    list_filter = ['id', 'title']
    search_fields = ('title', )
    inlines = (ProductImageInline, )