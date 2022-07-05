from rest_framework import viewsets
from classified.serializer import ClassifiedSerilalizer
from classified.models import Classified
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100000


class ClassifiedViewSet(viewsets.ModelViewSet):
    """Exibindo todos os classificados"""
    queryset = Classified.objects.all().order_by('data')
    serializer_class = ClassifiedSerilalizer
    pagination_class = StandardResultsSetPagination
    