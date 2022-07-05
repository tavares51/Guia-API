from rest_framework import viewsets, filters
from advertising.serializar import AdvertisingSerializaer
from advertising.models import Advertising 
from datetime import datetime
from django_filters.rest_framework import DjangoFilterBackend


class AdvertisingViewSet(viewsets.ModelViewSet):
     """Exibindo todos os Anuncios"""
     queryset = Advertising.objects.all().filter(dataFinal__gte = datetime.now(), ativo=True)
     serializer_class = AdvertisingSerializaer
     filterset_fields = ['tipo']

     