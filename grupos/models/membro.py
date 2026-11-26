from django.conf import settings
from django.db import models


class PapelMembro(models.TextChoices):
    CRIADOR = 'CRIADOR', 'Criador / Administrador'
    MEMBRO = 'MEMBRO', 'Membro confiável'


class StatusConvite(models.TextChoices):
    PENDENTE = 'PENDENTE', 'Convite pendente'
    ACEITO = 'ACEITO', 'Aceito'
    RECUSADO = 'RECUSADO', 'Recusado'


class MembroGrupo(models.Model):
    grupo = models.ForeignKey(
        'grupos.GrupoConfianca',
        on_delete=models.CASCADE,
        related_name='membros'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='participacoes_grupos'
    )
    papel = models.CharField(
        'Papel no grupo',
        max_length=20,
        choices=PapelMembro.choices,
        default=PapelMembro.MEMBRO
    )
    status_convite = models.CharField(
        'Status do convite',
        max_length=20,
        choices=StatusConvite.choices,
        default=StatusConvite.ACEITO
    )
    criado_em = models.DateTimeField('Entrou em', auto_now_add=True)

    class Meta:
        verbose_name = 'Membro do Grupo'
        verbose_name_plural = 'Membros do Grupo'
        unique_together = ('grupo', 'usuario')

    def __str__(self):
        return f"{self.usuario} no grupo {self.grupo.nome}"
