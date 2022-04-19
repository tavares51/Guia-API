from rest_framework import viewsets
from address.serializer import AddressSerilalizer,SubscriberSerilalizer, CitySerilalizer, AddressSubscriberSerilalizer, SubscriberAddressSerilalizer
from address.models import Address, Subscriber, City

# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Endereços"""
    queryset = Address.objects.all()
    serializer_class = AddressSerilalizer

class SubscriberViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Assinantes"""
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberSerilalizer

class CityViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Municipios"""
    queryset = City.objects.all()
    serializer_class = CitySerilalizer

class AddressSubscriberViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Endereços com Assinantes"""
    queryset = Address.objects.all()
    serializer_class = AddressSubscriberSerilalizer

class SubscriberAddressViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Assinantes com Endereço"""
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberAddressSerilalizer