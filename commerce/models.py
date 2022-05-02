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
    valorPlano = models.DecimalField(blank=True, null=True, decimal_places = 2, max_digits=10, default=0.0)
    order = models.IntegerField(blank=True, null=True)

    def __str__(self) -> str:
        return self.tipoPlano

class CommerceType(models.Model):
    tipoComercio = models.CharField(max_length=60, blank=True)

    def __str__(self) -> str:
        return self.tipoComercio

class Commerce(models.Model):
    razaoSocial = models.CharField(max_length=60, blank=True)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True, null=True)
    numero = models.IntegerField(blank=True)
    telefoneFixo = models.CharField(max_length=15, blank=True)
    inicioPlano = models.DateTimeField(default=datetime.now, blank=True)
    fimPlano = models.DateTimeField(default=datetime.now, blank=True)
    valorTotal = models.DecimalField(blank=True, null=True, decimal_places = 2, max_digits=10, default=0.0)
    cobancaPeriodo = models.TextField(choices=ChoicePay.choices,max_length=20, default='NA')
    descricao = models.TextField(blank=True, null=True)

    tipoComercio = models.ManyToManyField(CommerceType)
    plano = models.ForeignKey(Plan, on_delete=models.CASCADE)
    endereco = models.ForeignKey(Address, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.razaoSocial + " - " + self.telefoneFixo

class SocialMidia(models.Model):
    MIDIA_CHOICES = ( 
	('WZ', 'WhatsApp'), 
    ('FB', 'Facebook'), 
    ('IN', 'Instagram'), 
	('EM', 'Email'), 
    ('YT', 'You Tube'), 
    ('TK', 'Tik Tok'), 
    ('TW', 'Twitter'), 
    ('NA', 'Nenhum')
    )
    tipoMidia = models.CharField(max_length=2, choices=MIDIA_CHOICES, default='NA')
    linkMidia = models.TextField(blank=True, null=True)
    contato = models.CharField(max_length=30, blank=True, null=True)

    comercio = models.ForeignKey(Commerce, related_name='socialmidias', on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.contato

class PhotoCommerce(models.Model):
    descricao = models.CharField(max_length=200, blank=True)
    foto = models.ImageField(upload_to='fotos/%d/%m/%Y/', blank=True)
    data = models.DateTimeField(default=datetime.now, blank=True)
    
    comercio = models.ForeignKey(Commerce, related_name='photocommerces', on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.descricao