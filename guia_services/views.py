from rest_framework import viewsets
from guia_services.serializer import *
from guia_services.models import *


class SurnameViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Apelidos"""
    queryset = Surname.objects.all()
    serializer_class = SurnameSerializer

class BussViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Hoários de Onibus"""
    queryset = Buss.objects.all()
    serializer_class = BussSerializer

class TemperatureViewSet(viewsets.ModelViewSet):
    """Exibindo Temperatura"""
    queryset = Temperature.objects.all().order_by('horario')
    serializer_class = TemperatureSerializer