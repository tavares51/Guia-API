from django.contrib import admin
from classified.models import Classified

class Classifieds(admin.ModelAdmin):
    list_display = ('id','titulo','contato','valor','data', 'conteudo', 'foto')
    list_display_links = ('id', 'titulo')
    search_fields = ('titulo', 'data')
    list_per_page = 20

admin.site.register(Classified, Classifieds)