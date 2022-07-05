from django.db import models
from datetime import datetime
from django.utils.translation import gettext_lazy as _


class ChoiceDay(models.TextChoices):
    SEMANAL = 'SEMANAL', _('Mensal')
    DIARIO = 'DIARIO', _('DIARIO')
    FIM_SEMANA = 'FIM_SEMANA', _('Fim de Semana')
    NA = 'NA', _('Na')

class ChoiceRange(models.TextChoices):
    MINICIPAL = 'MINICIPAL', _('Municipal')
    INTMUNICIPAL = 'INTMUNICIPAL', _('Inter-Municipal')

class Surname(models.Model):
    apelido = models.CharField(max_length=50, blank=True)
    contato = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.apelido

class Buss(models.Model):
    linha = models.CharField(max_length=60, blank=True, null=True)
    horario = models.DateTimeField(default=datetime.now, blank=True)
    viacao = models.CharField(max_length=60, blank=True, null=True)
    destino = models.CharField(max_length=60, blank=True, null=True)
    saida = models.CharField(max_length=60, blank=True, null=True)
    diaSemana = models.TextField(choices=ChoiceDay.choices,max_length=20, default='NA')
    alcance = models.TextField(choices=ChoiceRange.choices,max_length=30, default='NA')

    def __str__(self) -> str:
        return self.linha

class Temperature(models.Model):
    horario = models.DateTimeField(default=datetime.now, blank=True)
    max = models.IntegerField(blank=True, null=True)
    min = models.IntegerField(blank=True, null=True)
    umidade = models.IntegerField(blank=True, null=True)
    tempo = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self) -> str:
        return "Min %d - Max %d" % (self.min, self.max)