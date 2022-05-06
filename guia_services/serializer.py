from dataclasses import field
from pyexpat import model
from rest_framework import serializers
from guia_services.models import *


class SurnameSerializer(serializers.ModelSerializer):

     class Meta:
          model = Surname
          fields = '__all__'

class BussSerializer(serializers.ModelSerializer):

     class Meta:
          model = Buss
          fields = '__all__'

class TemperatureSerializer(serializers.ModelSerializer):

     class Meta:
          model = Temperature
          fields = '__all__'