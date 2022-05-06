from rest_framework import viewsets
from classified.serializer import ClassifiedSerilalizer
from classified.models import Classified

# Create your views here.
class ClassifiedViewSet(viewsets.ModelViewSet):
    """Exibindo todos os classificados"""
    queryset = Classified.objects.all().order_by('data')
    serializer_class = ClassifiedSerilalizer
    