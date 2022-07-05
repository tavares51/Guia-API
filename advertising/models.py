from pyexpat import model
from django.db import models
from django.utils.translation import gettext_lazy as _
from datetime import datetime

# Create your models here.
class Tipo(models.TextChoices):
     BANNER = 'BANNER', _('Banner')
     NORMAL = 'NORMAL', _('Normal')
     HEADER = 'HEADER', _('Header')

class Advertising(models.Model):
     empresa = models.CharField(null=True, blank=True, max_length=200)
     foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
     ativo = models.BooleanField(null=True, blank=True, default=True)
     tipo = models.TextField(choices=Tipo.choices,max_length=20, default='NORMAL')
     link = models.TextField(null=True, blank=True)
     dataInicio = models.DateTimeField(default=datetime.now, blank=True)
     dataFinal = models.DateTimeField(default=datetime.now, blank=True)

     def __str__(self) -> str:
        return self.empresa