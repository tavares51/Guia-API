from django.contrib import admin
from guia_services.models import *


class Surnames(admin.ModelAdmin):
     list_display = ('id','apelido','contato')
     list_display_links = ('id', 'apelido')
     search_fields = ('apelido','contato')
     list_per_page = 20

admin.site.register(Surname, Surnames)

class Buss_s(admin.ModelAdmin):
     list_display = ('id','linha','horario', 'viacao', 'destino', 'saida', 'diaSemana')
     list_display_links = ('id', 'linha')
     search_fields = ('linha','viacao', 'saida','destino')
     list_per_page = 20

admin.site.register(Buss, Buss_s)

class Temperatures(admin.ModelAdmin):
     list_display = ('id','tempo', 'max','min','horario')
     list_display_links = ('id', 'max', 'min')
     search_fields = ('tempo','max','min')
     list_per_page = 20

admin.site.register(Temperature, Temperatures)