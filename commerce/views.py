from rest_framework import viewsets, filters
from commerce.serializer import CommerceSerilalizer
from commerce.models import *
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100000

class CommerceViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Comercios Sem Filtro"""
    queryset = Commerce.objects.all().order_by('plano__order')
    serializer_class = CommerceSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['razaoSocial']
    filterset_fields = ['tipoComercio']

class CommerceAlphabeticalViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Comercios Sem Filtro"""
    queryset = Commerce.objects.all().order_by('plano__order')
    serializer_class = CommerceSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['^razaoSocial']
    filterset_fields = ['tipoComercio']