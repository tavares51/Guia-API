from django.contrib import admin
from commerce.models import *


# Register your models here.
class SocialMidia_inline(admin.TabularInline):
    model = SocialMidia
    extra = 1

class PhotoCommerce_inline(admin.TabularInline):
    model = PhotoCommerce
    extra = 1

class Plans(admin.ModelAdmin):
    list_display = ('id','tipoPlano','valorPlano','order')
    list_display_links = ('id', 'tipoPlano')
    search_fields = ('tipoPlano','valorPlano')
    list_per_page = 20

admin.site.register(Plan, Plans)

class SocialMidias(admin.ModelAdmin):
    list_display = ('id','tipoMidia','linkMidia','contato')
    list_display_links = ('id', 'tipoMidia')
    search_fields = ('tipoMidia','contato')
    list_per_page = 20

class PhotoCommerces(admin.ModelAdmin):
    list_display = ('id','descricao','foto','data')
    list_display_links = ('id', 'tipoMidia')
    search_fields = ('descricao','data')
    list_per_page = 20

class CommerceTypes(admin.ModelAdmin):
    list_display = ('id','tipoComercio')
    list_display_links = ('id', 'tipoComercio')
    list_per_page = 20

admin.site.register(CommerceType, CommerceTypes)

class Commerces(admin.ModelAdmin):
    list_display = ('id','razaoSocial','foto','numero','telefoneFixo','descricao','cobancaPeriodo')
    list_display_links = ('id', 'razaoSocial', 'telefoneFixo')
    search_fields = ('razaoSocial','telefoneFixo')
    list_per_page = 20
    inlines  = (SocialMidia_inline, PhotoCommerce_inline, )

admin.site.register(Commerce, Commerces)
admin.site.register(PhotoCommerce)
admin.site.register(SocialMidia)