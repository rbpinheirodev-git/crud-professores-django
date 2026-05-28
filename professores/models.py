from django.db import models
from simple_history.models import HistoricalRecords

class Professor(models.Model):
  name = models.CharField(max_length=100, null=False, blank=False, verbose_name='Nome')
  cpf = models.CharField(max_length=11, unique=True, null=False, verbose_name='CPF')
  email = models.EmailField(unique=True, null=False, blank=False, verbose_name='E-mail')
  telephone = models.CharField(max_length=20, unique=True, null=False, blank=False, verbose_name='Contato')
  especialty = models.CharField(max_length=150, null=False, blank=False, verbose_name='Especialização')
  hiring = models.DateTimeField(auto_now_add=True, verbose_name='Data de Contratação')
  status = models.BooleanField(default=True)

  history = HistoricalRecords()

  def __str__(self):
    return self.name


