from rest_framework import serializers
from classified.models import Classified

class ClassifiedSerilalizer(serializers.ModelSerializer):
    
    class Meta:
        model = Classified
        fields = '__all__'
