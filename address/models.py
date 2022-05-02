from functools import update_wrapper
from django.db import models
from django.utils.translation import gettext_lazy as _


class City(models.Model):
    STATE_CHOICES = ( 
	('AC', 'Acre'), ('AL', 'Alagoas'), ('AP', 'Amapá'), 
	('AM', 'Amazonas'), ('BA', 'Bahia'), ('CE', 'Ceará'), 
	('DF', 'Distrito Federal'), ('ES', 'Espírito Santo'), 
	('GO', 'Goiás'), ('MA', 'Maranhão'), ('MT', 'Mato Grosso'), 
	('MS', 'Mato Grosso do Sul'), ('MG', 'Minas Gerais'), 
	('PA', 'Pará'), ('PB', 'Paraíba'), ('PR', 'Paraná'), 
	('PE', 'Pernambuco'), ('PI', 'Piauí'), ('RJ', 'Rio de Janeiro'),
	('RN', 'Rio Grande do Norte'), ('RS', 'Rio Grande do Sul'), 
	('RO', 'Rondônia'), ('RR', 'Roraima'), ('SC', 'Santa Catarina'), 
	('SP', 'São Paulo'), ('SE', 'Sergipe'), ('TO', 'Tocantins')
    )
    cidade = models.CharField(max_length=201)
    estado = models.CharField(max_length=2, choices=STATE_CHOICES)
    
    def __str__(self) -> str:
        return self.cidade
    
class Address(models.Model):
    ADRESS_CHOICES = (
        ('r','Rua'),('av', 'Avenida'),(u'pça', u'Praça'), ('est', 'Estrada')
    )
    logradouro = models.CharField(max_length=250)
    tipo  = models.CharField(max_length=3, choices=ADRESS_CHOICES)
    cep = models.CharField(max_length=9, blank=True)
    cidade = models.ForeignKey(City, on_delete=models.CASCADE)
    bairro = models.CharField(max_length=50, blank=True)
    
    def __str__(self) -> str:
        return self.logradouro
    
class Subscriber(models.Model):
    nomeAssinante = models.CharField(max_length=55, blank=True)
    sobreNomeAssinante = models.CharField(max_length=55, blank=True)
    numero = models.IntegerField(blank=True)
    telefoneFixo = models.CharField(max_length=15, blank=True)

    endereco = models.ForeignKey(Address, related_name='subscribers', on_delete=models.CASCADE, blank=True)

    def __str__(self) -> str:
        return self.nomeAssinante + " " + self.sobreNomeAssinante
        