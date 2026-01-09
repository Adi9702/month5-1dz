import hashlib
# это библиотека Python для создания хешей
from django.core.cache import cache

PRODCUST_VEST_KEY = "products:ver"
# здесь задаём ключ для хранения версии кэша продуктов

# ниже функция чтобы узнавать текущую версию кэша продуктов
def get_products_ver():
    ver = cache.get(PRODCUST_VEST_KEY)

    if ver is None:
        cache.set(PRODCUST_VEST_KEY, 1 , timeout=None)
        return 1
    return int(ver)

# функуия чтобы новые данные продуктов использовались автоматически
def bump_products_ver():
    try:
        cache.incr(PRODCUST_VEST_KEY)
        # Это нужно, чтобы очистить устаревший кэш, когда продукты обновляются
    except Exception:
        cache.set(PRODCUST_VEST_KEY, 2 , timeout=None)

# функция для создания ключей кэша на основе префикса и запроса
def build_cache_key(prefix : str, request) -> str:
    raw = request.get_full_path().encode("utf-8")
    h = hashlib.md5(raw).hexdigest()
    ver = get_products_ver()
    return f"{prefix}:v{ver}:{h}"


