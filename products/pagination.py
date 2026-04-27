from rest_framework.pagination import CursorPagination

class JijiWherePagination(CursorPagination):
    page_size = 10
    ordering = '-created_at'
    cursor_query_param = 'record'