from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination



class StudentPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 100
    limit_query_param = 'records'
