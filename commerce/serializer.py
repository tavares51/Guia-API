from dataclasses import field
from pyexpat import model
from rest_framework import serializers
from commerce.models import Commerce, Plan, SocialMidia, PhotoCommerce


class SocialMidiaSerializer(serializers.ModelSerializer):

     class Meta:
          model = SocialMidia
          fields = ['tipoMidia', 'contato', 'linkMidia']

class PhotoCommerceSerializer(serializers.ModelSerializer):

     class Meta:
          model = PhotoCommerce
          fields = ['foto']

class PlanSerSerializer(serializers.ModelSerializer):

     class Meta:
          model = Plan
          fields = ['tipoPlano']

class CommerceSerilalizer(serializers.ModelSerializer):
     socialmidias = SocialMidiaSerializer(many=True, read_only=True)
     photocommerces = PhotoCommerceSerializer(many=True, read_only=True)
     plano = serializers.SlugRelatedField(
        many=False,
        read_only=True,
        slug_field='tipoPlano'
     )
     tipoComercio = serializers.StringRelatedField(many=True)
     class Meta:
          model = Commerce
          fields = [
               'razaoSocial', 
               'telefoneFixo', 
               'numero', 
               'endereco', 
               'tipoComercio',
               'plano',
               'foto',  
               'photocommerces',
               'socialmidias'
          ] 
          depth = 4
