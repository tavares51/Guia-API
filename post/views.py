from rest_framework import viewsets, generics, filters
from post.serializer import PostSerilalizer
from post.models import Post
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100000

# Create your views here.
class PostViewSet(viewsets.ModelViewSet):
    """Exibindo todos os posts"""
    queryset = Post.objects.all().order_by('data')
    serializer_class = PostSerilalizer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter, filters.SearchFilter]
    pagination_class = StandardResultsSetPagination
    search_fields = ['tipo', 'titulo']
    ordering_fields = ['data']
    filterset_fields = ['tipo']