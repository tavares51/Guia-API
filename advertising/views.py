from rest_framework import viewsets, filters
from advertising.serializar import AdvertisingSerializaer
from advertising.models import Advertising 
from datetime import datetime


class AdvertisingViewSet(viewsets.ModelViewSet):
     """Exibindo todos os Anuncios"""
     queryset = Advertising.objects.all().filter(dataFinal__gte = datetime.now(), ativo=True)
     serializer_class = AdvertisingSerializaer
     