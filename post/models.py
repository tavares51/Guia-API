from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from ckeditor_uploader.fields import RichTextUploadingField
from ckeditor.fields import RichTextField 


class TipoPost(models.TextChoices):
    NOTICIA = 'NOTICIA', _('Notícia')
    DESTAQUE = 'DESTAQUE', _('Destaque')
    TURISMO = 'TURISMO', _('Turismo')
    SOCIAL = 'SOCIAL', _('Festa e Eventos')
    CLASSIFICADO = 'CLASSIFICADO', _('Classificado')

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=200, blank=True)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
    conteudo = RichTextField(blank=True, null=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    data = models.DateTimeField(default=datetime.now, blank=True)
    tipo = models.TextField(choices=TipoPost.choices,max_length=20, default='NOTICIA')

    def __str__(self) -> str:
        return self.titulo

class ImagePost(models.Model):
    descricao = models.CharField(max_length=200, blank=True)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
    data = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self) -> str:
        return self.descricao