from rest_framework.pagination import PageNumberPagination
# Позволяет разбивать список продуктов на страницы

class StandartPagination(PageNumberPagination):
    page_size = 20
    # По умолчанию возвращает 20 объектов на страницу
    page_size_query_param = 'page_size'
    max_page_size = 100
    # Позволяет клиенту указывать размер страницы через параметр запроса 'page_size', но не более 100
    