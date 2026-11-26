from django.conf import settings
from django.db import models


class EstadoCompartilhamento(models.TextChoices):
    ATIVO = 'ATIVO', 'Compartilhamento Ativo'
    PAUSADO = 'PAUSADO', 'Pausado Temporariamente'
    ENCERRADO = 'ENCERRADO', 'Encerrado'


class CompartilhamentoLocalizacao(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='compartilhamentos_emitidos'
    )
    grupo = models.ForeignKey(
        'grupos.GrupoConfianca',
        on_delete=models.CASCADE,
        related_name='compartilhamentos'
    )
    permissao_concedida = models.BooleanField('Permissão de localização concedida', default=True)
    estado = models.CharField(
        'Estado',
        max_length=20,
        choices=EstadoCompartilhamento.choices,
        default=EstadoCompartilhamento.ATIVO
    )
    latitude = models.DecimalField('Latitude', max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField('Longitude', max_digits=9, decimal_places=6, null=True, blank=True)
    ultima_atualizacao = models.DateTimeField('Última atualização', auto_now=True)

    class Meta:
        verbose_name = 'Compartilhamento de Localização'
        verbose_name_plural = 'Compartilhamentos de Localização'
        unique_together = ('usuario', 'grupo')

    def __str__(self):
        return f"{self.usuario} -> {self.grupo.nome} ({self.get_estado_display()})"
