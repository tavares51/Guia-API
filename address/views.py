from urllib import request
from rest_framework import viewsets, filters
from address.serializer import AddressSerilalizer,SubscriberSerilalizer, CitySerilalizer, AddressSubscriberSerilalizer, SubscriberAddressSerilalizer
from address.models import Address, Subscriber, City
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.conf.urls import url
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100000

class AddressViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Endereços"""
    queryset = Address.objects.all()
    serializer_class = AddressSerilalizer
    pagination_class = StandardResultsSetPagination

class SubscriberViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Assinantes"""
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberSerilalizer
    pagination_class = StandardResultsSetPagination

class CityViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Municipios"""
    queryset = City.objects.all()
    serializer_class = CitySerilalizer
    pagination_class = StandardResultsSetPagination

class AddressSubscriberAlphabeticalViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Endereços com Assinantes"""
    queryset = Address.objects.all()
    serializer_class = AddressSubscriberSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [ filters.SearchFilter]
    search_fields = ['^logradouro']

class AddressSubscriberViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Endereços com Assinantes"""
    queryset = Address.objects.all()
    serializer_class = AddressSubscriberSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [ filters.SearchFilter]
    search_fields = ['logradouro']

class SubscriberAddressAlphabeticalViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Assinantes com Endereço"""
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberAddressSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend,  filters.SearchFilter]
    search_fields = ['^nomeAssinante']

class SubscriberAddressViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Assinantes com Endereço"""
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberAddressSerilalizer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend,  filters.SearchFilter]
    search_fields = ['nomeAssinante']