from rest_framework import viewsets, generics, filters
from post.serializer import PostSerilalizer
from post.models import Post
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.
class PostViewSet(viewsets.ModelViewSet):
    """Exibindo todos os posts"""
    queryset = Post.objects.all().order_by('data')
    serializer_class = PostSerilalizer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter, filters.SearchFilter]
    search_fields = ['tipo', 'titulo']
    ordering_fields = ['data']
    filterset_fields = ['tipo']