from django.db import models

# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=100, blank=False, default='')
    lastname = models.CharField(max_length=100,blank=False, default='')
    email = models.CharField(max_length=80,blank=False, default='')
    phone = models.CharField(max_length=15,blank=False, default='')
    message = models.CharField(max_length=350,blank=False, default='')