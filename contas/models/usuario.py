from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    email = models.EmailField('E-mail', unique=True)
    nome_completo = models.CharField('Nome completo', max_length=150)
    deficiencia_fisica = models.CharField('Deficiência física', max_length=100, blank=True)
    descricao_deficiencia = models.TextField('Descrição da necessidade', blank=True)
    preferencias_mobilidade = models.CharField('Preferências de mobilidade', max_length=200, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'nome_completo']

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['nome_completo']

    def __str__(self):
        return self.nome_completo or self.email
