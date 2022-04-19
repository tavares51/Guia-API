from django.contrib import admin
from address.models import Address, City, Subscriber

class Addressfields(admin.ModelAdmin):
    list_display = ('id','cidade','logradouro','cep','tipo')
    list_display_links = ('id', 'logradouro')
    search_fields = ('logradouro', 'tipo')
    list_per_page = 20

admin.site.register(Address, Addressfields)

class Cityfields(admin.ModelAdmin):
    list_display = ('id','cidade','estado')
    list_display_links = ('id', 'cidade')
    search_fields = ('cidade','estado')
    list_per_page = 20

admin.site.register(City, Cityfields)

class Subscriberfields(admin.ModelAdmin):
    list_display = ('id','nomeAssinante','sobreNomeAssinante', 'numero', 'telefoneFixo', 'endereco')
    list_display_links = ('id', 'nomeAssinante')
    search_fields = ('nomeAssinante','sobreNomeAssinante')
    list_per_page = 20

admin.site.register(Subscriber, Subscriberfields)

