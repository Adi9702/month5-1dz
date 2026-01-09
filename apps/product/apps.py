from django.apps import AppConfig
# импортируем для настройки приложения

class ProductConfig(AppConfig):
    # настройки приложения Product
    default_auto_field = 'django.db.models.BigAutoField'
    # указываем тип поля по умолчанию
    name = 'apps.product'
    # указываем полное имя приложения

    def ready(self):
        import apps.product.signals
        # импортируем сигналы при готовности приложения
