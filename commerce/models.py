from django.db import models
from address.models import Address
from datetime import datetime
from django.utils.translation import gettext_lazy as _

# Create your models here.
class ChoicePay(models.TextChoices):
    MENSAL = 'MENSAL', _('Mensal')
    TRIMESTRAL = 'TRIMESTRAL', _('Trimestral')
    SEMESTRAL = 'SEMESTRAL', _('Semestral')
    ANUAL = 'ANUAL', _('Anual')
    NA = 'NA', _('Na')

class Plan(models.Model):
    tipoPlano = models.CharField(max_length=201)
    valorPlano = models.DecimalField(blank=True, null=True, decimal_places = 2, max_digits=10)

    def __str__(self) -> str:
        return self.tipoPlano


class SocialMidia(models.Model):
    MIDIA_CHOICES = ( 
	('WZ', 'WhatsApp'), ('FB', 'Facebook'), ('IN', 'Instagram'), 
	('EM', 'Email'), ('YT', 'You Tube'), ('TK', 'Tik Tok'), ('TW', 'Twitter'), ('NA', 'Nenhum')
    )
    tipoMidia = models.CharField(max_length=2, choices=MIDIA_CHOICES, default='NA')
    linkMidia = models.TextField(blank=True, null=True)
    contato = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self) -> str:
        return self.contato

class PhotoCommerce(models.Model):
    descricao = models.CharField(max_length=200, blank=True)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
    data = models.DateTimeField(default=datetime.now, blank=True)

class Commerce(models.Model):
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True, null=True)
    tipoCobranca = models.TextField(choices=ChoicePay.choices,max_length=20, default='NA')
    valor = models.DecimalField(blank=True, null=True, decimal_places = 2, max_digits=10)

