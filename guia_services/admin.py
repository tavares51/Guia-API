from django.contrib import admin
from guia_services.models import *


class Surnames(admin.ModelAdmin):
     list_display = ('id','apelido','contato')
     list_display_links = ('id', 'apelido')
     search_fields = ('apelido','contato')
     list_per_page = 20

admin.site.register(Surname, Surnames)

class Buss_s(admin.ModelAdmin):
     list_display = ('id','linha','horario', 'viacao', 'destino', 'saida', 'diaSemana', 'alcance')
     list_display_links = ('id', 'linha')
     search_fields = ('linha','viacao', 'saida','destino','alcance')
     list_per_page = 20

admin.site.register(Buss, Buss_s)
