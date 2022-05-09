from django.contrib import admin
from advertising.models import Advertising

# Register your models here.
class Advertisings(admin.ModelAdmin):
     list_display = ('id','empresa','foto','ativo','tipo','link','dataInicio','dataFinal')
     list_display_links = ('id', 'empresa')
     search_fields = ('empresa','ativo')
     list_per_page = 20


admin.site.register(Advertising, Advertisings)