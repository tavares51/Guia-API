from django.contrib import admin
from post.models import Post, ImagePost

class Posts(admin.ModelAdmin):
    list_display = ('id','titulo','autor','subtitulo','data','tipo','conteudo', 'foto')
    list_display_links = ('id', 'titulo')
    search_fields = ('titulo','autor')
    list_per_page = 20

admin.site.register(Post, Posts)


class ImagePosts(admin.ModelAdmin):
    list_display = ('id','descricao','data','foto')
    list_display_links = ('id', 'descricao')
    list_per_page = 20

admin.site.register(ImagePost, ImagePosts)
