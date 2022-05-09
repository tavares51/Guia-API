from rest_framework import serializers
from advertising.models import Advertising

class AdvertisingSerializaer(serializers.ModelSerializer):

     class Meta:
          model = Advertising
          fields = '__all__'