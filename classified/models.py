from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _


class Classified(models.Model):
    titulo = models.CharField(max_length=200)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
    conteudo = models.TextField(blank=True)
    data = models.DateTimeField(default=datetime.now, blank=True)
    valor = models.CharField(max_length=20, blank=True)
    contato = models.CharField(max_length=14, blank=True)

    def __str__(self):
        return self.titulo


