import secrets
from django.conf import settings
from django.db import models


class GrupoConfianca(models.Model):
    criador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='grupos_criados'
    )
    nome = models.CharField('Nome do grupo', max_length=100)
    descricao = models.CharField('Descrição / Propósito do grupo', max_length=255, blank=True)
    codigo_acesso = models.CharField('Código de acesso único', max_length=32, unique=True, editable=False)
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Grupo de Confiança'
        verbose_name_plural = 'Grupos de Confiança'
        ordering = ['-criado_em']

    def save(self, *args, **kwargs):
        if not self.codigo_acesso:
            self.codigo_acesso = secrets.token_hex(6).upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome
