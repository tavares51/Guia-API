from rest_framework import viewsets, generics
from post.serializer import PostSerilalizer
from post.models import Post

# Create your views here.
class PostViewSet(viewsets.ModelViewSet):
    """Exibindo todos os posts"""
    queryset = Post.objects.all()
    serializer_class = PostSerilalizer
