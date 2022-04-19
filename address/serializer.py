from dataclasses import field
from rest_framework import serializers
from address.models import Address, Subscriber, City


class SubscriberSerilalizer(serializers.ModelSerializer):

    class Meta:
        model = Subscriber
        fields = ['nomeAssinante', 'sobreNomeAssinante', 'telefoneFixo', 'numero']

class SubscriberAddressSerilalizer(serializers.ModelSerializer):

    class Meta:
        model = Subscriber
        fields = '__all__' 
        depth = 2
        
class CitySerilalizer(serializers.ModelSerializer):

    class Meta:
        model = City
        fields = '__all__'

class AddressSerilalizer(serializers.ModelSerializer):
    cidade = CitySerilalizer(
        many=False,
        read_only=True
    )
    
    class Meta:
        model = Address
        fields = ['logradouro', 'tipo', 'cep', 'cidade', 'bairro']
        depth = 1

class AddressSubscriberSerilalizer(serializers.ModelSerializer):

    subscribers = SubscriberSerilalizer(many=True, read_only=True)
    class Meta:
        model = Address
        fields = ['logradouro', 'bairro', 'cidade', 'subscribers']
        depth = 1
