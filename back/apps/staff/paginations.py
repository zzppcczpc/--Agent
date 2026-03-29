from rest_framework.pagination import PageNumberPagination


class StaffListPagination(PageNumberPagination):
    page_query_param = "page"
    page_size_query_param = 'size'
    page_size = 10  # 默认每页10条
    max_page_size = 100  # 最大每页100条